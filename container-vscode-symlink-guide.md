# 用宿主机软链接让 VSCode 打开容器内仓库

## 背景

VSCode Remote-SSH 连接的是宿主机文件系统。如果代码仓库只存在于容器里，直接 `crictl exec -it <container> bash` 进去可以操作代码，但 VSCode 不方便直接打开容器内路径。

一个实用做法是：在宿主机上创建软链接，指向 containerd 运行中容器的 `rootfs` 里的仓库路径。这样 VSCode 打开宿主机软链接，就等价于编辑容器里的仓库文件。

## 当前机器上的例子

远程宿主机：`114.67.164.59`

容器短 ID：`aeb52454209f3`

已有软链接：

```bash
/root/go2_rl_gym_container -> /run/containerd/io.containerd.runtime.v2.task/k8s.io/aeb52454209f352744afb71897bc3a3901e1cf64794b527d8e16de5c25486a66/rootfs/home/go2_rl_gym
```

新增软链接：

```bash
/root/rl_training_container -> /run/containerd/io.containerd.runtime.v2.task/k8s.io/aeb52454209f352744afb71897bc3a3901e1cf64794b527d8e16de5c25486a66/rootfs/home/rl_training
```

VSCode 连接宿主机后，可以直接打开：

```bash
/root/rl_training_container
```

## 操作步骤

### 1. 找到容器完整 ID

```bash
crictl ps --no-trunc
```

找到目标容器，例如：

```text
aeb52454209f352744afb71897bc3a3901e1cf64794b527d8e16de5c25486a66   ...   gpu
```

注意：`crictl exec -it aeb52454209f3 bash` 可以用短 ID，但 containerd 的 `rootfs` 路径里通常要用完整 ID。

### 2. 确认容器里的仓库路径

```bash
crictl exec -it aeb52454209f3 bash
```

进入容器后检查仓库：

```bash
ls -la /home
ls -la /home/rl_training
git -C /home/rl_training rev-parse --show-toplevel
```

确认没问题后退出容器：

```bash
exit
```

### 3. 在宿主机创建软链接

如果已经有一个可用的 `go2` 软链接，推荐从它反推当前容器的 `rootfs`，这样不容易写错：

```bash
GO2_LINK=/root/go2_rl_gym_container
GO2_TARGET=$(readlink -f "$GO2_LINK")
ROOTFS=${GO2_TARGET%/home/go2_rl_gym}

REPO_IN_CONTAINER=/home/rl_training
LINK_ON_HOST=/root/rl_training_container

test -d "$ROOTFS$REPO_IN_CONTAINER/.git"
ln -s "$ROOTFS$REPO_IN_CONTAINER" "$LINK_ON_HOST"
```

如果没有现成软链接，也可以直接用完整容器 ID 拼路径：

```bash
CID=aeb52454209f352744afb71897bc3a3901e1cf64794b527d8e16de5c25486a66
ROOTFS=/run/containerd/io.containerd.runtime.v2.task/k8s.io/$CID/rootfs

REPO_IN_CONTAINER=/home/rl_training
LINK_ON_HOST=/root/rl_training_container

test -d "$ROOTFS$REPO_IN_CONTAINER/.git"
ln -s "$ROOTFS$REPO_IN_CONTAINER" "$LINK_ON_HOST"
```

### 4. 验证软链接

```bash
ls -ld /root/rl_training_container
readlink -f /root/rl_training_container
git -C /root/rl_training_container rev-parse --show-toplevel
```

能看到 Git 仓库根目录就说明软链接可用。

## 重新生成软链接

这个软链接依赖当前运行中容器的 rootfs 路径。如果容器重建了，容器 ID 会变化，旧链接会失效。

失效时删除旧软链接并重建：

```bash
rm /root/rl_training_container
```

然后重新执行上面的创建步骤。

注意：这里删除的是软链接本身，不是容器里的仓库目录。执行前可以先确认：

```bash
ls -ld /root/rl_training_container
```

如果第一列以 `l` 开头，例如 `lrwxrwxrwx`，说明它是软链接。

## 常见问题

### VSCode 打开后文件不见了

大概率是容器重建后 rootfs 路径变了。重新用 `crictl ps --no-trunc` 找新的完整容器 ID，然后重建软链接。

### `git` 命令提示不是仓库

检查软链接是否指到了正确目录：

```bash
readlink -f /root/rl_training_container
ls -la /root/rl_training_container/.git
```

如果 `.git` 不存在，说明 `REPO_IN_CONTAINER` 写错了，或者容器里的仓库路径不是 `/home/rl_training`。

### 宿主机上打不开路径

确认容器还在运行：

```bash
crictl ps | grep aeb52454209f3
```

如果容器不在运行，containerd 的 rootfs 路径可能不存在，软链接自然不可用。
