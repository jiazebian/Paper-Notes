---
date: 2026-11-05
language: zh-CN
type: literature-survey
window_start: 2024-11-05
window_end: 2026-11-05
priority_start: 2025-11-05
selected_papers: 7
updated: 2026-11-10
reading_mode: overview
source_version: formal-conference-pdfs
---

# 方向三：Flow Matching 的改进及其与强化学习的结合

调研日期：2026-11-05。正式发表窗口：2024-11-05—2026-11-05，重点为最近一年。精选 **7 篇**，其中 5 篇在最近一年上线。按照 [Dreamer 4 学习心得](Dreamer_v4_learning_note.md) 的问题划分，先看生成方法的改进，再看它们如何成为可优化的动作策略。

## 1. 论文总表

| 编号与论文                                                                                                           | 正式渠道            | 研究层次/设置         | 核心机制                                  | 可借鉴之处与边界                            |
| --------------------------------------------------------------------------------------------------------------- | --------------- | --------------- | ------------------------------------- | ----------------------------------- |
| F1 [One Step Diffusion via Shortcut Models][F1]                                                                 | ICLR 2025       | 通用生成；另含控制应用     | 增加步长条件，以自举一致性支持大步生成                   | Dreamer 4 的直接方法来源之一；自举目标质量很重要       |
| F2 [Mean Flows for One-step Generative Modeling][F2]                                                            | NeurIPS 2025 主会 | 通用生成方法；主要为图像    | 学习区间平均速度，支持一步生成                       | 为动作策略提供新参数化；原论文未验证 RL 策略收益          |
| F3 [Flow Q-Learning][F3]                                                                                        | ICML 2025       | 离线及离线到在线 RL     | FQL：行为 flow 与受约束的一步策略共同训练             | 简单而有代表性的基线；存在蒸馏误差与约束取舍              |
| F4 [Flow Matching Policy Gradients][F4]                                                                         | ICLR 2026       | 在线 on-policy RL | FPO：用条件 flow matching 损失变化构造 PPO 比率代理 | 绕开精确似然，采样器选择较灵活；代理并非精确概率比           |
| F5 [PolicyFlow: Policy Optimization with Continuous Normalizing Flow in Reinforcement Learning][F5]             | ICLR 2026       | 在线 on-policy RL | 基于速度场变化近似重要性比率，加入 Brownian 正则         | 同时关注优化与模式覆盖；有近似与正则参数                |
| F6 [Flow Matching with Injected Noise for Offline-to-Online Reinforcement Learning][F6]                         | ICLR 2026       | 离线到在线 RL        | FINO：训练路径注入噪声、熵引导采样                   | 处理离线拟合与在线探索的差异；额外候选采样有成本            |
| F7 [Direct Flow Q-Learning][F7]                                                                                 | ICML 2026       | 离线及离线到在线 RL     | DFQL：以代理目标把终端 Q 梯度送入各步速度场             | 保留迭代策略，避免 BPTT/蒸馏；理论含近似条件           |

表中 F1/F2 改变生成模型的训练与参数化，F3—F7 处理决策学习。两类贡献共同构成这个方向，不能只按最终回报比较。

## 2. 逐篇粗略解读

### 先理解共同基座：生成一个动作，和优化这个动作，是两件相接的事

Flow matching 可以把高斯噪声逐渐变成图像，也可以在给定状态后把噪声变成动作。以噪声在生成时间 0、数据在生成时间 1 的记法为例，训练时取噪声 $z$ 和数据样本 $x$，构造插值点，再让网络预测这对样本给出的移动方向：

$$
x_\tau=(1-\tau)z+\tau x,\qquad
\mathcal L_{\mathrm{CFM}}
=\mathbb E\big[\|v_\theta(x_\tau,\tau;c)-(x-z)\|_2^2\big].
$$

其中 $c$ 是条件；图像生成中可以是类别，动作生成中则是状态或观测。训练只需在随机插值点回归速度；采样却需要从新噪声出发，沿网络给出的速度场积分。这解释了为什么“训练时只计算一个时间点”与“生成时需要多步”可以同时成立。

还要区分**每一对噪声与数据之间的直线**和**网络学到的整体生成轨迹**。同一个插值点可能来自不同配对，平方误差回归学到的是这些方向的条件平均。这个平均速度场的轨迹一般仍是弯曲的，因此把普通 flow 的积分直接压成一步，不能自动保留生成质量。F1、F2 就从这里改变预测对象；F3—F7 则进一步处理动作价值、策略更新或探索。原文采用的时间方向并不完全一致，下面在 MeanFlow 中保留其“数据 0、噪声 1”的记法，并明确采样方向。[F1 §2、图 2][F1-pdf] [F2 §3、图 2][F2-pdf]

### F1. Shortcut Models：让网络知道这次要跨多远

**原文：** [One Step Diffusion via Shortcut Models][F1]；[本地 PDF][F1-local]。

#### 问题是怎么来的

这篇论文研究如何用一个模型、一次训练，同时支持一步、少步和多步生成。它沿用 flow matching 的噪声到数据建模方式，在网络输入中增加“希望跨越的步长”，再联合训练局部速度和大步跳转。图像实验使用 DiT 与图像潜表示；控制实验则建立在 Diffusion Policy 的观测条件动作生成框架上。

困难在于，普通速度网络只回答“当前位置朝哪里走”，没有学习“一次跨过较长区间应该走到哪里”。沿弯曲轨迹走一个大步会偏离目标。预训练多步教师再单独蒸馏虽然能缩短推理，却引入额外训练阶段；Shortcut Models 希望把这两件事放在同一训练过程中。[原文 §2—3][F1-pdf]

#### 重要创新如何组成方法

网络输出 $S_\theta(x_\tau,\tau,d)$，输入除了当前样本和生成时间，还包括步长 $d$。实际更新是 $x_{\tau+d}=x_\tau+dS_\theta(x_\tau,\tau,d)$。这里的输出是这段区间的平均移动方向，能够随步长变化；当 $d=0$ 时，它退回普通 flow 的局部速度。

大步监督不需要每次运行完整教师。作者先让模型连续走两次小步，再把两次位移合起来，监督一次两倍步长的预测。为了看清这个关系，设 $x'=x_\tau+dS_{\bar\theta}(x_\tau,\tau,d)$，则大步目标为：

$$
y_{2d}=\operatorname{sg}\!\left[
\frac{S_{\bar\theta}(x_\tau,\tau,d)+S_{\bar\theta}(x',\tau+d,d)}{2}
\right].
$$

$\operatorname{sg}$ 表示把右侧当作固定监督，不沿它更新参数；$\bar\theta$ 表示用于构造目标的 EMA 参数。关键是第二次查询发生在**模型实际走到的 $x'$**，而不是重新取一条数据直线上的点。这让大步目标跟随同一条生成轨迹。二进制步长又让信息可以从细步逐层传到整段跳转。[原文式 (3)—(5)、§3.1；图 3][F1-pdf]

完整训练由两个相互支撑的目标组成，下面省略各自的采样分布：

$$
\mathcal L_{\mathrm{Shortcut}}
=\mathbb E\|S_\theta(x_\tau,\tau,0)-(x-z)\|_2^2
+\mathbb E\|S_\theta(x_\tau,\tau,2d)-y_{2d}\|_2^2.
$$

第一项用真实数据给局部运动提供依据，第二项教网络把局部能力组成大步能力。只做后者，模型可能自洽却没有学到数据分布。原文图 3 将这两种监督并排画出，正好说明它们为何需要一起训练。

#### 怎样训练和使用

每个批次混合普通 flow 监督与自举监督；作者采用约四分之三的前者、四分之一的后者，并用 EMA 与 weight decay 稳定自举。执行时从噪声出发，选择预算 $M$，使用 $d=1/M$ 连续更新；一步时直接跨过整个生成区间。变的是同一样本内部的计算预算，机器人环境仍按正常时间推进。[原文 §3.1、算法 1—2][F1-pdf]

#### 实验说明了什么

同架构比较和采样步数曲线显示，Shortcut 在减少步数时比普通 flow 更能保持质量，同时保留多步生成能力；这支持“需要专门训练大步预测”的设计。Push-T、Transport 实验进一步表明，把相同思想用于动作生成，可以用一次前向获得有竞争力的控制表现。这里的策略由示范学习，控制成功率支持少步动作建模，不代表论文已经解决奖励驱动的策略优化。[原文 §5.1—5.2、表 1、图 4；§5.5、图 7][F1-pdf]

#### 值得学什么

值得借鉴的是用真实局部监督支撑自举，再把步长变成可学习条件。它也是理解 Dreamer 4 少步世界生成的直接入口：shortcut 让一帧内部少走几次生成更新，如何利用想象轨迹学习策略则由另一个训练环节负责。

### F2. MeanFlow：直接预测一个区间的平均速度

**原文：** [Mean Flows for One-step Generative Modeling][F2]；[本地 PDF][F2-local]。

#### 问题是怎么来的

MeanFlow 同样研究从零训练一步生成模型，但它从预测对象的定义入手：既然推理需要的是整段位移，就直接学习区间平均速度。论文沿用 flow matching 的连续运输设定和 DiT 图像生成主干，新增的是双时间条件、平均速度恒等式，以及由此形成的训练目标。

与 Shortcut 的离散两小步自举不同，MeanFlow 先问“平均速度与瞬时速度之间必须满足什么关系”。它希望利用这个关系训练网络，避免在训练中显式计算整条轨迹积分。[原文 §3—4.1][F2-pdf]

#### 重要创新如何组成方法

**1．先把平均速度、瞬时速度和两种时间条件分清。**

MeanFlow 沿用“数据在时间 0、噪声在时间 1”的方向，采样时从 1 走向 0。训练时可以用 $z_t^{\mathrm{train}}=(1-t)x+t\epsilon$ 构造插值点；下面的推导则先沿速度场的**实际 ODE 轨迹** $z(t)$ 展开，它满足：

$$
\frac{dz(t)}{dt}=v(z(t),t).
$$

其中 $v$ 是当前位置的瞬时速度。训练时单对样本的直线插值，与这个整体速度场的轨迹要分开理解：后者通常是弯曲的。

现在固定一个目标时间 $r$，取同一轨迹上的两个位置 $z(r)$、$z(t)$，且 $r<t$。从 $r$ 到 $t$ 的位移，就是这段轨迹上瞬时速度的积分：

$$
z(t)-z(r)=\int_r^t v(z(\tau),\tau)\,d\tau.
$$

**平均速度就是位移除以时长。** 因此论文定义：

$$
u(z(t),r,t)
=\frac{z(t)-z(r)}{t-r}
=\frac{1}{t-r}\int_r^t v(z(\tau),\tau)\,d\tau.
$$

这里 $u$ 和 $v$ 都是与 $z$ 同维度的向量。$u$ 的两个时间输入分别表示“希望到达的时间 $r$”和“当前时间 $t$”。知道 $u$ 后，就能直接得到 $z(r)=z(t)-(t-r)u$，这正是一步生成希望使用的操作。以下先讨论数学上定义的真实场 $u,v$，稍后再用网络 $u_\theta$ 逼近它。[原文 §3、§4.1、式 (2)—(4)][F2-pdf]

**2．第一个等式来自乘积求导：位移的变化率就是瞬时速度。**

为了避免先被多变量记号干扰，暂时把“沿轨迹观察到的平均速度”写成一个单变量函数：

$$
U(t):=u(z(t),r,t).
$$

固定 $r$，平均速度的定义就变成：

$$
(t-r)U(t)=\int_r^t v(z(\tau),\tau)\,d\tau.
$$

现在对两边求 $t$ 的导数。左边有两个随 $t$ 变化的因子，按乘积法则：

$$
\frac{d}{dt}\big[(t-r)U(t)\big]
=\underbrace{\frac{d(t-r)}{dt}}_{1}U(t)
+(t-r)\frac{dU(t)}{dt}.
$$

右边是沿固定轨迹、从固定下限 $r$ 积到上限 $t$ 的积分。上限增加一点，就多积入末端的一小段，所以由微积分基本定理：

$$
\frac{d}{dt}\int_r^t v(z(\tau),\tau)\,d\tau
=v(z(t),t).
$$

把两边放在一起，再移项：

$$
U(t)+(t-r)\frac{dU(t)}{dt}=v(z(t),t)
\quad\Longrightarrow\quad
\boxed{u=v-(t-r)\frac{du}{dt}}.
$$

最后一式只是恢复论文的简写，其中 $du/dt$ 指的就是 $dU(t)/dt$。这一步没有额外假设一个学习规则，它是平均速度定义的直接结果。**当前瞬时速度与整段平均速度之间的差，等于时长乘上平均速度沿轨迹的变化率。** 固定 $r$ 很重要：如果 $r$ 也跟着变，求导还会出现下限变化的项。[原文式 (4)—(6)][F2-pdf]

可以用一维例子核对：取轨迹 $z(t)=t^2$，瞬时速度就是 $v(t)=2t$，区间平均速度为：

$$
U(t)=\frac{t^2-r^2}{t-r}=t+r,
\qquad \frac{dU}{dt}=1.
$$

代回刚才的恒等式，得到 $2t-(t-r)\times1=t+r$，正好等于平均速度。这也解释了修正项的意义：这条轨迹在加速，末端瞬时速度大于整段平均速度，所以要减去一个量。

**3．第二个等式来自链式法则：位置变化和时间变化都影响 $u$。**

虽然我们把沿轨迹的量简写成 $U(t)$，但函数 $u(z,r,t)$ 实际接收三个输入。随着 $t$ 增加，位置输入 $z(t)$ 在变，时间输入 $t$ 也在变，而这次推导中的 $r$ 固定。

先看 $z$ 只有一个分量的情形。多元函数的链式法则给出：

$$
\frac{d}{dt}u(z(t),r,t)
=\frac{\partial u}{\partial z}\frac{dz}{dt}
+\frac{\partial u}{\partial r}\underbrace{\frac{dr}{dt}}_{0}
+\frac{\partial u}{\partial t}\underbrace{\frac{dt}{dt}}_{1}.
$$

其中，$\partial_tu$ 是**把位置 $z$ 与目标时间 $r$ 保持不动，只改变时间输入**时，$u$ 的变化率。$du/dt$ 则沿实际轨迹观察，位置也在移动，所以通常不等于 $\partial_tu$。再代入 ODE 的 $dz/dt=v$，就得到一维形式 $(\partial u/\partial z)v+\partial_tu$。

现在扩展到D维线性空间，当 $z\in\mathbb R^D$、$u\in\mathbb R^D$ 时，每个输出分量 $u_i$ 都可能依赖每个位置分量 $z_j$。逐分量写，就是：

$$
\frac{du_i}{dt}
=\sum_{j=1}^{D}\frac{\partial u_i}{\partial z_j}v_j
+\frac{\partial u_i}{\partial t}.
$$

把这些“输出对输入的偏导数”按行列排起来，就得到 **Jacobian（雅可比矩阵）**：

$$
J_z u:=\left[\frac{\partial u_i}{\partial z_j}\right]_{i,j=1}^{D}.
$$

第 $i$ 行说明输出 $u_i$ 对各个位置分量有多敏感；第 $j$ 列对应改变输入 $z_j$ 的影响。于是上面的逐分量求和，可以整体写为：

$$
\boxed{\frac{du}{dt}=J_z u\,v+\partial_tu}.
$$

$J_z u\,v$ 表示“沿当前位置的运动方向 $v$ 移动，导致输出变化多快”，$\partial_tu$ 表示“时间输入自身变化，导致输出变化多快”。两部分相加，才是沿轨迹看到的全部变化。[原文式 (7)—(8)][F2-pdf]

**4．JVP 就是只计算某个输入变化方向带来的输出变化。**

对一个向量函数 $F(y)$，Jacobian $J_F(y)$ 记录所有输入分量对所有输出分量的影响。如果已经指定输入将按方向 $q$ 变化，我们真正需要的只是矩阵与这个向量的乘积：

$$
\underbrace{J_F(y)q}_{\text{Jacobian–vector product，JVP}}
=\lim_{h\to0}\frac{F(y+hq)-F(y)}{h}.
$$

也就是说，JVP 回答：**输入沿 $q$ 的方向稍微动一下，输出会以什么速度变化？** 上面的极限是它的数学含义；实际自动微分可以沿网络运算直接计算这一方向上的导数，无需先把完整 Jacobian 矩阵列出来，也不必用两个近邻点做数值差分。

用一个人为构造的二维函数演示。设 $F(z_1,z_2)=(z_1^2,\ z_1z_2)$，在 位置 $z=(1,2)$，沿方向 $q=(3,4)$ 移动。它的 Jacobian 和 JVP 为：

$$
J_F(1,2)=
\begin{pmatrix}
2z_1&0\\
z_2&z_1
\end{pmatrix}_{z=(1,2)}
=\begin{pmatrix}2&0\\2&1\end{pmatrix},
\qquad
J_Fq=
\begin{pmatrix}2&0\\2&1\end{pmatrix}
\begin{pmatrix}3\\4\end{pmatrix}
=\begin{pmatrix}6\\10\end{pmatrix}.
$$

这表示输入从 $(1,2)$ 变为 $(1+3h,2+4h)$ 时，输出从 $(1,2)$ 变为约 $(1+6h,2+10h)$，忽略 $h^2$ 及更高阶项。我们关心的只是方向 $(3,4)$ 对应的输出变化 $(6,10)$。

回到 MeanFlow，网络的完整输入是 $y=(z,r,t)$，沿实际轨迹时，这些输入的变化方向是 $q=(v,0,1)$。$q$ 就是完整输入 $y=(z(t),r,t)$ 对时间 $t$ 的导数。因此论文真正计算的是一个包含全部输入的 JVP：

$$
\operatorname{JVP}_{(z,r,t)}[u;(v,0,1)]
=
\begin{bmatrix}J_z u&\partial_r u&\partial_tu\end{bmatrix}
\begin{pmatrix}v\\0\\1\end{pmatrix}
=J_z u\,v+\partial_tu
=\frac{du}{dt}.
$$

所以，**完整输入上的一次 JVP 已经包含 $\partial_tu$，算完后不要再加一次。** 对图像潜表示这样维度很高的输入，完整的空间 Jacobian 有 $D\times D$ 个元素，而 JVP 直接返回一个 $D$ 维变化向量，这就是作者采用它的计算动机。[原文第 5 页、算法 1][F2-pdf]

**5．把这两个求导关系变成网络的训练目标。**

到这里，真实平均速度满足的关系已经清楚。接下来用网络 $u_\theta$ 近似它：给定 $(z,r,t)$，网络输出平均速度预测；对网络输入求 JVP，获得目标中所需的导数项。这些是对输入的导数，和最后“对参数 $\theta$ 求梯度来更新网络”承担不同职责。

训练时不必先积分生成一条完整轨迹。作者采样数据 $x$、噪声 $\epsilon$ 和时间对 $r\le t$，构造 $z=z_t^{\mathrm{train}}=(1-t)x+t\epsilon$，使用已知配对速度 $v_{\mathrm{cond}}=\epsilon-x$。原文将真实关系里的速度替换成这个可采样的条件速度，构造训练用的导数估计与回归目标：

$$
D_\theta
:=\operatorname{JVP}_{(z,r,t)}
\left[u_\theta;(v_{\mathrm{cond}},0,1)\right]
=J_z u_\theta\,v_{\mathrm{cond}}+\partial_tu_\theta,
$$

$$
u_{\mathrm{tgt}}=v_{\mathrm{cond}}-(t-r)D_\theta,
\qquad
\mathcal L_{\mathrm{MF}}
=\mathbb E\|u_\theta(z,r,t)-\operatorname{sg}(u_{\mathrm{tgt}})\|_2^2.
$$

这里 $\operatorname{sg}$ 表示本次更新把目标视为常量：虽然目标也用了当前网络的 JVP，但参数更新只通过左侧预测传播，不继续对目标里的导数求导。这就避免了对 JVP 再做高阶参数求导。右侧目标并非现成的真实平均速度标签，而是由已知条件速度与当前网络共同构造的自举目标。

当 $r=t$ 时，修正项的系数变成零，目标回到瞬时速度匹配；较长区间则通过修正项学习平均速度。网络是在 $r<t$ 时逼近前面的区间定义，在 $r=t$ 时学习其极限 $u=v$。**双时间条件说明要跨哪段区间，恒等式把难算的积分监督改写为局部可计算关系，JVP 则高效算出该关系中的方向导数。**[原文式 (9)—(12)、算法 1—2][F2-pdf]

论文还把 classifier-free guidance 作用于所学习的目标场，使网络直接表示引导后的运输。这样一步采样时不用再分别运行条件和无条件网络，有助于保留真正的 1-NFE，而不是把两次前向称为一步。[原文 §4.2][F2-pdf]

#### 怎样训练和使用

训练时采样图像、噪声与 $r\le t$，构造 $z_t$，计算平均速度预测和 JVP，再回归停止梯度的目标。原文还调整时间对分布、$r=t$ 的比例及损失权重。推理只需采样 $\epsilon$，计算 $\hat x=\epsilon-u_\theta(\epsilon,0,1)$；少步生成也可按区间重复相同操作。

#### 实验说明了什么

ImageNet-256 的大模型在一次函数求值下达到 FID 3.43；表 1 对双时间条件、时间采样、损失等设计做消融，表 2 比较一步生成方法。它们支持“平均速度可以作为可训练的一步生成对象”，其 RL 意义需要由后续动作策略论文进一步检验。[原文 §5、表 1—2][F2-pdf]

#### 值得学什么

这项工作展示了怎样把推理时需要的数学量，变成训练时可计算的监督。与 Shortcut 相比，二者都处理有限区间运输，但一个通过离散组合建立大步目标，一个从连续恒等式构造目标。

本人评价：相比于short cut，本文把flow matching的跨步去噪变成了一个连续可导的事情，使用起来应该可以更加灵活

### F3. FQL：让行为模型学分布，让一步策略接受价值优化

**原文：** [Flow Q-Learning][F3]；[本地 PDF][F3-local]。

#### 问题是怎么来的

FQL 研究离线 RL：数据中同一状态可能有多个合理动作，策略既要表达这些模式，又要从中学出高回报行为。它建立在**行为约束 actor–critic** 上，使用 flow 拟合行为分布，同时增加一个以噪声为输入的一步动作网络，交给后者承担价值最大化。状态任务使用状态条件网络，视觉任务再加入图像编码。

直接把多步生成动作放进 $-Q(s,a)$ 会要求梯度穿过整个积分链。只按价值给数据加权或从候选中选优，又不能以相同方式利用 critic 对动作的局部改进方向。FQL 因而重新分配了模型职责。[原文 §2—3、图 1—3][F3-pdf]

#### 重要创新如何组成方法

行为 flow 的速度场 $v_\beta(s,x_\tau,\tau)$ 只用数据动作做条件 flow matching，积分后得到 $\mu_\beta(s,z)$。它负责提供复杂行为先验，**不直接接受 Q 梯度**。

第二个网络 $\mu_\omega(s,z)$ 一次输出动作。训练时向两个模型输入同一个 $z$，使学生靠近对应的行为动作，同时通过 critic 调整输出。完整 actor 目标为：

$$
\mathcal L_{\mathrm{actor}}(\omega)
=\mathbb E_{s,z}\left[
-Q_\phi(s,\mu_\omega(s,z))
+\alpha\|\mu_\omega(s,z)-\operatorname{sg}(\mu_\beta(s,z))\|_2^2
\right].
$$

第一项通过动作导数提升价值，第二项同时承担蒸馏和行为约束。由于 $\mu_\beta$ 的输出在此被视为固定目标，Q 梯度只穿过一步学生。噪声仍会改变学生输出，因此一步策略可以是复杂随机策略，并不因只运行一次网络就变成单一高斯或确定性动作。

共享噪声还给出一个具体的分布耦合：上述平方距离上界于学生与行为分布的平方二阶 Wasserstein 距离。这说明该约束关心动作在欧氏空间中偏移多远，而不是只关心概率密度的比值；它也解释了为什么允许适量的行为附近改进。[原文式 (7)—(9)、Wasserstein remark][F3-pdf]

#### 怎样训练和使用

每轮从数据取转移，交替更新行为 flow、一步学生和 critic。critic 使用一步学生产生下一状态动作，拟合 Bellman 目标 $r+\gamma\bar Q(s',\mu_\omega(s',z'))$。行为教师在训练中仍要积分生成蒸馏目标，部署则只保留一步学生。在线微调时将新转移加入数据，继续相同更新即可。[原文算法 1、§5.2][F3-pdf]

#### 实验说明了什么

评测覆盖 73 个 OGBench 与 D4RL 任务，包括状态、像素和离线到在线设置。尤其值得看图 5：共享架构的 flow 方法只改变策略提取方式，回报就有明显差异；FQL 优于加权回归、直接 BPTT 与候选选优对照。这比单纯比较 flow 和高斯更直接地支持其职责划分。图 7 同时说明行为约束系数 $\alpha$ 仍需随任务调整。[原文表 2、§5.2、图 5—9][F3-pdf]

个人评价：为了拟合扩散模型和离线强化学习，设定了两个训练目标，这是非常妥协的结果，至少在数学层面上不如《方向2》的D4

### F4. FPO：用匹配损失的变化替代难算的动作似然比

**原文：** [Flow Matching Policy Gradients][F4]；[本地 PDF][F4-local]。这里的 FPO 指 David McAllister 等人的 Flow Policy Optimization。

#### 问题是怎么来的

FPO 研究从零训练在线 flow 策略。它沿用 PPO 的轨迹采集、advantage 估计和 clipping 更新，把高斯动作分布换成状态／观测条件 flow，再用条件 flow matching 损失构造更新比率。

PPO 需要判断同一个动作在新旧策略下的概率变了多少。flow 虽然容易采样，但精确动作密度通常需要额外积分与散度计算。把每一步去噪都当成内部 MDP 可以绕开最终密度，却会把训练绑定到特定随机采样链。FPO 选择在完整动作层面构造代理目标。[原文 §3.1—3.2、§3.5][F4-pdf]

#### 重要创新如何组成方法

对已执行的动作 $a$，将它与新噪声插值，比较网络预测与已知配对速度的误差。把多个生成时间和噪声上的误差平均，得到逐动作损失估计 $\widehat{\mathcal L}_{\mathrm{CFM},\theta}(a;s)$。新旧网络**使用相同的时间与噪声样本**，从而减少两者差值中的采样波动。

若新网络更容易把噪声输送到这个动作，它的匹配损失就下降。FPO 将这种变化转成正比率，再放进 PPO 的 clipped objective：

$$
\hat\rho_\theta
=\exp\!\left(
\widehat{\mathcal L}_{\mathrm{CFM},\mathrm{old}}
-\widehat{\mathcal L}_{\mathrm{CFM},\theta}\right),
$$

$$
J_{\mathrm{FPO}}=
\mathbb E\left[\min\left(
\hat\rho_\theta\hat A,
\operatorname{clip}(\hat\rho_\theta,1-\varepsilon,1+\varepsilon)\hat A
\right)\right].
$$

因此，正 advantage 鼓励降低该动作的匹配误差，负 advantage 鼓励相反调整，clipping 限制代理更新幅度。论文通过加权去噪损失与 ELBO 的关系解释这个构造。需要保留的关键区别是：ELBO 比率还含新旧模型的变分间隙，有限 Monte Carlo 样本取指数也会带来估计偏差；即使增加样本消除了估计噪声，也不会自动使它变成真实动作概率比。[原文式 (5)—(20)、§3.3—3.4][F4-pdf]

#### 怎样训练和使用

旧策略通过 flow 采样器与环境交互，收集完整动作和奖励，按常规方式估计 advantage。保存每个动作对应的时间—噪声样本及旧损失，在多个优化 epoch 中重新计算新损失，更新策略和 value 网络。策略更新无需沿实际生成轨迹反传；采集和执行时仍需采样生成动作。由于训练目标不以某条随机去噪链的转移概率为基础，可以使用不同 flow／diffusion 采样方案。[原文算法 1、§3.5][F4-pdf]

#### 实验说明了什么

双目标网格展示同一位置可以产生通往不同目标的动作；MuJoCo Playground 与人形控制实验表明可以从零训练，并在若干条件信息不足的设置下优于高斯 PPO。Monte Carlo 样本数实验说明代理估计的质量会影响学习。两类实验分别支持分布表达能力和更新可用性，不能仅凭能生成多个模式就推导全部任务的回报优势。[原文 §4、图 1—4][F4-pdf]

#### 值得学什么

FPO 把生成模型已有的训练误差转成了策略更新接口。它和 FQL 解决不同问题：FQL 让 Q 梯度进入一步 actor，FPO 让 PPO 式更新能作用于难以计算最终密度的 flow 策略。

个人点评：和《方向2》的D5比较像，都是flow matching策略+PPO在线强化学习，本算法不需要构造新的输出标准差的噪声网络

### F5. PolicyFlow：在条件比率之外，单独处理模式覆盖

**原文：** [PolicyFlow: Policy Optimization with Continuous Normalizing Flow in Reinforcement Learning][F5]；[本地 PDF][F5-local]。

#### 问题是怎么来的

PolicyFlow 也研究在线 PPO 式优化，但其策略由“flow 生成的中心动作”和“终端高斯噪声”组成。它沿用条件连续归一化流，以神经网络表示状态条件速度场；新增的两部分分别解决更新成本和行为模式塌缩：用局部速度变化近似条件概率比，用 Brownian regularizer 鼓励分布扩展。

作者关心的并不只是能否表示多个动作峰。即使模型容量足够，如果奖励更新很快把概率集中到少数峰，剩余模式也不会自然被利用。于是，怎样便宜地更新策略、怎样保留探索所需的分布覆盖，需要分别设计。[原文 §2、§4][F5-pdf]

#### 重要创新如何组成方法

可以先把整套方法想成两件事：**用一个能生成多种动作的 flow 代替普通高斯策略，再让它既能根据奖励更新，又不至于很快只剩一种行为。** 前半件事需要一个便宜的 PPO 概率比；后半件事需要一个不依赖复杂密度计算的探索正则。下面按理解这两个设计所需的顺序展开。

为接续前文，沿用 $\Phi_\theta$ 表示 flow 的终点，用 $\tau\in[0,1]$ 表示一次动作生成内部的时间；它与环境交互的第几步是两回事。

**1. 先看策略究竟怎样产生一个动作。**

给定环境状态 $s$，先抽一个与动作同维的高斯潜变量 $z\sim\mathcal N(0,I)$代表初始噪声。可以把 $z$ 看成一次生成的随机起点。速度网络 $v_\theta(s,x,\tau)$ 接收状态、当前生成位置和生成时间，输出下一瞬间往哪里走、多快走。将它从 $\tau=0$ 积分到 $\tau=1$，得到中心动作：

$$
\frac{d x^\theta_\tau}{d\tau}
=v_\theta(s,x^\theta_\tau,\tau),\qquad
x^\theta_0=z,\qquad
\Phi_\theta(s,z)=x^\theta_1.
$$

最后再加一层高斯噪声，才是送给环境的动作：

$$
a=\Phi_\theta(s,z)+n,\qquad
n\sim\mathcal N(0,\Sigma_\theta).
$$

这里有两次不同的随机性。改变 $z$，会经过 flow 得到不同的中心动作；终端噪声 $n$ 则让动作在这个中心附近抖动。**固定 $s,z$ 后，中心动作就固定了，剩下的随机性只有高斯噪声。** 因而条件分布很简单：

$$
\pi_\theta(a\mid s,z)
=\mathcal N\!\left(a;\Phi_\theta(s,z),\Sigma_\theta\right).
$$

但如果只给定 $s$，还需要把所有 $z$ 对应的中心综合起来：

$$
\pi_\theta(a\mid s)
=\int p(z)\,
\mathcal N\!\left(a;\Phi_\theta(s,z),\Sigma_\theta\right)\,dz.
$$

这个分布可以有多个峰，也可能很难计算密度。于是出现了一个有用的结构：**最终动作分布可以复杂，而记录了生成所用的 $z$ 后，条件密度仍然容易算。**

**2. 为什么 PPO 可以使用“给定 $z$ 的概率比”？**

PPO 通常写出的比率是 $\pi_\theta(a\mid s)/\pi_{\mathrm{old}}(a\mid s)$，但刚才已经看到，flow 策略的这个边缘密度很难算。PolicyFlow 的处理是把生成动作时用过的 $z$ 一起保留。因为新旧策略使用相同且固定的潜变量分布 $p(z)$，在固定状态下有下面的精确变形：

$$
\begin{aligned}
&\mathbb E_{a\sim\pi_\theta(\cdot\mid s)}
\left[A_{\mathrm{old}}(s,a)\right]\\
&=\int p(z)\int \pi_\theta(a\mid s,z)
A_{\mathrm{old}}(s,a)\,da\,dz\\
&=\mathbb E_{\substack{z\sim p(z)\\
a\sim\pi_{\mathrm{old}}(\cdot\mid s,z)}}
\left[
\frac{\pi_\theta(a\mid s,z)}
{\pi_{\mathrm{old}}(a\mid s,z)}
A_{\mathrm{old}}(s,a)
\right].
\end{aligned}
$$

最后一步只是乘除同一个旧策略条件密度，将“按新策略取平均”改成“按旧策略采样，再乘一个权重”。也可以看成是在联合变量 $(z,a)$ 上做重要性采样：联合密度中的 $p(z)$ 在新旧比率里直接约掉了。

所以，**使用条件比率前提是保留当时真正用来产生动作的那个 $z$。** 

**3. 两个高斯的比率，怎样变成“终点移动了多少”？**

现在固定一条旧数据的 $s,z,a$。简写旧中心为 $\Phi_{\mathrm{old}}=\Phi_{\mathrm{old}}(s,z)$，新旧中心的变化为：

$$
\Delta\Phi=\Phi_\theta(s,z)-\Phi_{\mathrm{old}}(s,z).
$$

采样时加进去的那一次噪声e
$$
e=a-\Phi_{\mathrm{old}}.
$$
比如旧中心为 $2$，实际动作为 $2.3$，那么 $e=0.3$。现在若新中心向右移动 $0.1$，实际动作离新中心就只剩 $0.2$。这个关系写成公式是：

$$
a-\Phi_\theta
=(a-\Phi_{\mathrm{old}})
-(\Phi_\theta-\Phi_{\mathrm{old}})
=e-\Delta\Phi.
$$

高斯密度只取决于样本离均值有多远，以及协方差有多大。因此把坐标原点挪到旧中心，条件概率比就可以精确改写成：

$$
r_\theta(s,z,a)
=\frac{\mathcal N(a;\Phi_\theta,\Sigma_\theta)}
{\mathcal N(a;\Phi_{\mathrm{old}},\Sigma_{\mathrm{old}})}
=\frac{\mathcal N(e;\Delta\Phi,\Sigma_\theta)}
{\mathcal N(e;0,\Sigma_{\mathrm{old}})}.
$$

为了看清它在判断什么，暂时假设新旧协方差相同，都等于 $\sigma^2 I$。高斯的公共归一化系数相消后，有：

$$
\begin{aligned}
\log r_\theta
&=-\frac{\|e-\Delta\Phi\|^2-\|e\|^2}{2\sigma^2}\\
&=\frac{e^\top\Delta\Phi}{\sigma^2}
-\frac{\|\Delta\Phi\|^2}{2\sigma^2}.
\end{aligned}
$$

第一项看中心是否朝着这次采到的动作移动，第二项惩罚移得太远。仍用刚才的一维示例，取 $\sigma=0.5$、$e=0.3$、$\Delta\Phi=0.1$，就得到 $\log r=0.1$，即新策略下该动作的密度约为旧策略的 $1.105$ 倍。若动作的 advantage 为正，优化会倾向于提高这样的比率；若 advantage 为负，方向则相反。

到这里都是高斯的精确代数变形。但还有一个昂贵的量：**新中心 $\Phi_\theta$ 必须通过新 flow 的 ODE 积分才能得到，反向传播还要经过整条生成链。** 旧中心可以在采样时保存，不必重算；训练的主要麻烦是每次参数更新都要重新计算新中心。[对应原文式 (8)][F5-pdf]

**4. 为了省掉新 ODE，论文用速度的变化估计终点的变化。**

上一部分算概率比，需要知道动作中心移动了多少：$\Delta\Phi=\Phi_\theta-\Phi_{\mathrm{old}}$。旧中心已经保存，但新中心需要重新运行 ODE 才能得到。论文的做法是：**不计算新中心，改为在一个位置比较新旧网络的速度，用速度差代替中心的位移。** 具体分三步。

第一步，在随机起点 $z$ 和已保存的旧中心 $\Phi_{\mathrm{old}}$ 之间画一条直线。随机抽一个生成时间 $\tau\in[0,1]$，取直线上的对应位置：

$$
\bar x_\tau=(1-\tau)z+\tau\Phi_{\mathrm{old}}.
$$

例如 $\tau=0.5$，就取起点和旧中心的中点。这个位置直接用已有数据算出，不需要运行 ODE，也不要求真实生成路径是一条直线。

第二步，把**同一个状态、同一个位置、同一个生成时间**分别输入新旧速度网络，计算输出的差：

$$
\Delta v_\tau
=v_\theta(s,\bar x_\tau,\tau)
-v_{\mathrm{old}}(s,\bar x_\tau,\tau).
$$

第三步，在上一部分的高斯比率中，**直接用这次算出的 $\Delta v_\tau$ 替换原本需要的 $\Delta\Phi$**：

$$
\underbrace{
\frac{\mathcal N(e;\Delta\Phi,\Sigma_\theta)}
{\mathcal N(e;0,\Sigma_{\mathrm{old}})}
}_{\text{原本的条件概率比}}
\quad\approx\quad
\underbrace{
\frac{\mathcal N(e;\Delta v_\tau,\Sigma_\theta)}
{\mathcal N(e;0,\Sigma_{\mathrm{old}})}
}_{\hat\rho_\theta(\tau)\text{：实际使用的比率代理}}.
$$

这里 $e=a-\Phi_{\mathrm{old}}$，仍然是实际动作相对旧中心的偏移，也就是采样时加进去的那次噪声。

为什么想到用速度差？直觉是：**生成过程的速度改变了，最终生成的动作中心也会改变。** 论文用直线上各个时间的速度差平均，近似整个生成过程带来的终点变化：

$$
\Delta\Phi\approx
\mathbb E_{\tau\sim U[0,1]}[\Delta v_\tau].
$$

实际训练时，每条样本随机取一个时间，用该时间的速度差构造比率代理，再参与下一部分的 PPO 更新。这是为节省计算采用的近似，并不表示一次速度差就等于真实终点位移，也不保证得到真实概率比的无偏估计。

这样，每条样本只需在一个位置查询新旧速度网络，就能算出更新需要的比率代理，省掉了重新生成新中心以及经过整条 ODE 的反向传播。[对应原文式 (9)—(13)、算法 1][F5-pdf]

**5. 将这个代理接入 PPO，奖励就能训练速度网络。**

有了 $\hat\rho_\theta$，优化目标沿用 PPO 的形式：

$$
J_{\mathrm{Flow}}
=\mathbb E\left[
\min\!\left(
\hat\rho_\theta A_{\mathrm{old}},
\operatorname{clip}(\hat\rho_\theta,1-\epsilon,1+\epsilon)
A_{\mathrm{old}}
\right)
\right].
$$

奖励影响速度网络的路径因而是：**环境回报形成 advantage，advantage 决定提高或降低比率，代理比率通过局部速度差给新速度网络提供梯度。** 这也解释了与 FPO 的区别：这里依靠“记录潜变量后的条件高斯”和“速度差近似中心位移”，FPO 则通过 flow-matching 损失差的指数构造另一种比率代理。[对应原文式 (12)—(13)][F5-pdf]

但到这里，只解决了“怎样根据奖励训练”。即使 flow 能表示左右两种绕行，训练也可能很快把大多数随机起点都送到同一类动作附近。为了继续利用多种行为，论文再加一个塑造速度场的正则。

**6. Brownian 正则想解决什么问题？**

前面的 PPO 更新会让策略偏向高回报动作，但也可能让生成的动作越来越集中，最后只剩少数几种行为。Brownian 正则希望给 flow 加一点“向周围展开”的倾向，帮助保留探索的多样性。

它借用了布朗运动会让分布扩散的想法。论文用“负 score”表示一种局部朝密度降低方向移动的参考方向，可以直观理解为：**让样本有机会离开过于集中的区域，而不是一直挤在一起。** 实际方法用旧速度网络构造这个参考方向，无需计算复杂的动作密度。[对应原文 §4.1][F5-pdf]

**7. Brownian 残差具体在比较什么？**

训练时，仍使用第 4 部分的插值点 $\bar x_\tau$。论文定义：

$$
\eta_\tau
=\underbrace{(1-\tau)v_\theta(s,\bar x_\tau,\tau)}_{\text{缩放后的新速度}}
-\underbrace{\left(\bar x_\tau-\tau v_{\mathrm{old}}(s,\bar x_\tau,\tau)\right)}_{\text{旧网络构造的扩散参考目标}}.
$$

**残差就是“新网络的输出”和“希望它靠近的参考目标”之间的差。** 左边这一项来自新速度网络，右边这一项由插值点和冻结的旧速度网络算出。时间系数是这个正则设计的一部分，用缩放后的形式可以避免临近生成终点时出现除以零的问题。

训练时惩罚 $\|\eta_\tau\|^2$：差得越远，惩罚越大；减小这个差，就会推动新速度向参考目标靠近，让动作生成过程保留扩散倾向。旧网络负责提供目标，梯度只更新新网络。

因此，这一项可以理解成：**奖励目标让动作更有用，Brownian 正则则鼓励生成的动作保持一定多样性。** 它是受扩散理论启发的实际构造，不是对完整策略熵的精确计算。[对应原文式 (14)—(16)、§5 前的 remark][F5-pdf]

**8. 将奖励优化、flow 覆盖和终端噪声放到同一个目标里。**

最终最大化的目标为：

$$
J_{\mathrm{PolicyFlow}}
=J_{\mathrm{Flow}}
-w_b\mathbb E\|\eta_\tau\|_2^2
+w_gH\!\left(\mathcal N(0,\Sigma_\theta)\right).
$$

三个部分的分工可以连着理解：$J_{\mathrm{Flow}}$ 用 advantage 推动策略选择高回报动作；减去 Brownian 残差的平方，让中心动作的生成过程保留展开的倾向；加上终端高斯熵，则避免附加噪声很快缩到几乎为零。$w_b,w_g\geq0$ 决定后两种探索倾向的强度，它们与奖励目标共同决定最终行为。

从一条训练样本看，整个更新可以压缩成下面的数据流；其中 $z,\Phi_{\mathrm{old}},a,A$ 来自固定的旧策略数据，旧速度网络也冻结：

```mermaid
flowchart TD
    D["旧数据：状态 s、潜变量 z、旧中心、动作 a、advantage A"] --> X["抽取生成时间，构造插值点"]
    X --> V["在同一位置查询新旧速度网络"]
    V --> R["速度差 + 动作残差 → 高斯比率代理"]
    R --> P["advantage + PPO clipping → 奖励优化项"]
    V --> B["新速度 + 旧网络参考方向 → Brownian 残差"]
    P --> J["合并目标，更新速度网络和终端噪声参数"]
    B --> J
    H["终端高斯噪声的解析熵"] --> J
```

这里既没有给中间生成点另造一个环境奖励，也没有拿高回报动作做普通 flow-matching 拟合。环境奖励经 advantage 和概率比代理进入局部速度更新，Brownian 项再提供分布展开的倾向。采集下一轮数据时，仍要用更新后的速度网络积分生成动作中心。[对应原文式 (15)—(16)、算法 1][F5-pdf]

#### 怎样训练和使用

每轮固定旧策略，积分产生中心动作，再加高斯噪声与环境交互；用奖励和 value 网络计算 GAE。随后在保存的潜变量与旧终点之间取插值点，优化比率代理、Brownian 正则和高斯熵，更新 value 网络。执行时仍从潜变量生成动作，因而更新阶段省掉 ODE 反传。

#### 实验说明了什么

MultiGoal 的图 2 是理解第二项设计的关键：在相同起点和对称目标奖励下，加入 Brownian 正则后的访问轨迹更均衡，优于只增加终端噪声或移除该正则的对照。MuJoCo Playground 与 PPO、FPO、DPPO 比较回报；IsaacLab 部分只比较 PPO。因此，多目标实验支持覆盖能力，控制基准支持实用表现，比较对象应按各实验分别看。[原文 §5、图 2—3、表 1][F5-pdf]

#### 值得学什么

丰富的策略表示和保留丰富行为是两个设计目标。PolicyFlow 的启发是把“如何更新”与“更新后是否还保有多种可用行为”同时纳入训练，但让它们各自有清楚的操作与验证。

个人点评：和F5一样是flow matching + ppo在线强化学习，对于ppo里的概率密度比的处理不一样，所以损失函数、训练细节也不一样（算法效率可能也不一样，这个不需要ppo训练时重新算一次动作a，算法精度可能也不一样，因为这个把某时刻的平均速度偏差作为整体速度偏差的近似）

### F6. FINO：把离线行为先验扩展成在线探索的起点

**原文：** [Flow Matching with Injected Noise for Offline-to-Online Reinforcement Learning][F6]；[本地 PDF][F6-local]。

#### 问题是怎么来的

FINO 研究离线预训练后如何利用有限在线交互继续改进。它**直接以 FQL(F3) 为基座**，保留行为 flow、一步 actor 和 critic；改动发生在行为先验的训练路径与在线动作选择上。

纯离线学习希望策略留在数据附近，但后续在线学习需要尝试新行为。如果行为教师把先验过度收缩到示范动作，一步学生即使保留了潜变量，也很难提出数据之外的有用候选。论文的迷宫例子展示了这种问题：离线数据只覆盖一条路线，继续模仿同一路线会限制探索其他通路。[原文 §2—3、图 1][F6-pdf]

#### 重要创新如何组成方法

理解 FINO，可以抓住两个相互配合的改动：**预训练时，让策略学会提出示范附近更多样的动作；在线交互时，再根据价值有选择地尝试这些动作。** 前者解决“有哪些动作可试”，后者解决“这一次试哪一个”。

**先接上 FQL：教师提供行为参照，学生根据 Q 值改进。**

FQL 中有三个网络。行为 flow 接收状态 $s$ 和随机起点 $z$，经过多步生成得到教师动作 $\mu_\beta(s,z)$；一步学生接收同样的 $s,z$，直接输出动作 $\mu_\omega(s,z)$；critic 用 $Q_\phi(s,a)$ 预测执行动作后能获得的累计回报。教师学习数据里的行为，学生则在靠近教师的同时提高价值。为看清这种联系，把 F3 的学生目标再写一次：

$$
\mathcal L_{\mathrm{student}}
=\mathbb E_{s,z}\left[
-Q_\phi(s,\mu_\omega(s,z))
+\lambda\left\|\mu_\omega(s,z)
-\operatorname{sg}(\mu_\beta(s,z))\right\|_2^2
\right].
$$

第一项鼓励学生输出高 Q 动作，第二项惩罚它偏离同一随机起点对应的教师动作；$\lambda$ 控制约束强度，$\operatorname{sg}$ 表示这次更新把教师输出当作固定参照。因此，**教师会生成哪些动作，也影响学生能在什么位置附近利用 Q 值改进。** FINO 保留这套关系，首先修改教师的学习方式。[原文 §2、式 (4)—(5)、§4.1][F6-pdf]

**第一个创新：训练教师时，把每个示范动作周围的一小片区域也纳入学习。**

普通 FQL 用随机噪声 $z$ 和数据动作 $a$ 构造插值 $x_\tau=(1-\tau)z+\tau a$。这里 $\tau\in[0,1]$ 是一次动作生成内部的时间。FINO 在插值位置上再注入一份噪声 $\epsilon_\tau$。其理论设计希望保留这样的条件路径：

$$
x_\tau+\epsilon_\tau\mid a
\sim\mathcal N\!\left(\tau a,
\left[1-(1-\eta)\tau\right]^2I\right),
\qquad
x_1+\epsilon_1\mid a\sim\mathcal N(a,\eta^2I).
$$

关键在右边：**终点仍以示范动作 $a$ 为中心，但保留了由 $\eta$ 控制的宽度。** 可以把它想成把动作空间里的每个示范点画成一小团。比如数据在某个状态下主要给出“向右转”的动作，教师现在还会学习覆盖转向力度略大或略小的邻近动作，给后续在线尝试留下余地。[原文 §4.1、命题 1、图 2][F6-pdf]

为得到上述路径，论文给出的噪声方差和速度回归目标为：

$$
\epsilon_\tau\sim\mathcal N(0,\alpha_\tau^2I),
\qquad
\alpha_\tau^2=(\eta^2-2\eta)\tau^2+2\eta\tau,
$$

$$
\mathcal L_{\mathrm{FINO}}
=\mathbb E\left\|
v_\beta(s,x_\tau+\epsilon_\tau,\tau)
-\big(a-(1-\eta)z\big)
\right\|_2^2.
$$

这里只需理解：速度网络训练时看到的是加了噪声的中间位置，回归目标也相应调整；$\eta=0$ 时就回到普通 FQL 的行为训练。实际实现采用另一种平滑噪声日程，并继续使用 $a-z$ 作目标，作者报告未观察到性能差异。。[原文式 (7)、§4.3][F6-pdf]

这项改动通过学生目标发挥作用：教师动作覆盖得更宽，学生的模仿参照也随之扩展；与此同时，负 Q 项仍推动学生向更有价值的方向调整。比如奖励朝动作空间的右侧增加，教师提供的覆盖扩展让学生有机会进一步向右改进。若仅在最终输出上临时加随机噪声，扰动本身不会参考 Q 值。论文附录 D.2 的二维例子正是用这个区别解释 FINO 的设计。[原文 §4.1、附录 D.2、图 8][F6-pdf]

**第二个创新：在线阶段，从多样候选中按价值随机选择，并动态调整选择的偏向程度。**

到了当前状态 $s$，让一步学生使用不同随机起点 $z_1,\ldots,z_N$，生成一组候选动作 $a_i=\mu_\omega(s,z_i)$。critic 分别打分，再将分数转换成抽中各候选的概率：

$$
p(i\mid s)=\frac{\exp(\xi Q_\phi(s,a_i))}
{\sum_j\exp(\xi Q_\phi(s,a_j))}.
$$

这对在线学习有意义，因为当前 Q 只是预测，暂时得分稍低的动作也可能带来有用的新经验。

作者进一步用策略熵作为动作多样性的指标，周期性地将其与目标熵比较，按式 (9) 调整 $\xi$。一步学生容易采样，却难以直接计算动作密度，所以这里会对同一状态采样许多动作，用多个高斯分布的混合模型（GMM）近似它们的分布，再估计熵。GMM 只承担这项测量工作，实际候选仍由学生产生。[原文 §4.2—4.3、式 (8)—(9)、附录 E.1][F6-pdf]

两项创新因此接了起来：带噪训练为学生提供更丰富的行为参照，在线采样再利用这些候选探索。论文图 6 的组件消融也支持这种配合：去掉噪声注入后，候选缺少多样性；保留候选却总选最高 Q，也会损失后期在线学习表现。[原文 §6.3、图 6][F6-pdf]

#### 怎样训练和使用

**离线预训练时，教师、学生和 critic 一起学习。** 教师用带噪 flow matching 学习扩展后的行为分布；学生用“提高 Q 值，同时靠近教师”的目标学习；critic 则从数据中的状态、动作、奖励和下一状态学习累计回报预测。此时尚不与环境交互，FINO 已经在为之后的探索准备动作覆盖。

**在线微调时，新增的是获取经验的方式。** 学生在当前状态提出多个候选，critic 打分，按上述概率抽一个去执行。得到真实奖励和下一状态后，把新转移加入经验，再继续更新三个网络，并周期性估计熵、调整 $\xi$。这样，新尝试带来的反馈能修正价值预测，也能逐渐改变教师和学生的行为。[原文算法 1、§4.2—4.3][F6-pdf]

```mermaid
flowchart LR
    D["训练经验"] --> B["带噪 flow 教师"]
    B -->|"教师动作：蒸馏参照"| A["一步学生"]
    D --> Q["critic"]
    Q -->|"Q 值：改进学生动作"| A
    A -->|"在线：生成多个候选"| S["按 Q 分数和 ξ 随机选一个"]
    Q -->|"候选评分"| S
    A -->|"周期性采样并估计熵"| T["调整 ξ"]
    T --> S
    S --> E["环境交互"]
    E -->|"新转移加入经验"| D
```

**评估时，仍由学生生成多个候选，再选 Q 值最高的动作。** “一步”描述的是每个候选只需一次学生网络前向计算；最终决策仍包含多候选生成和 critic 评分。理解本文的创新，重点就在于：它沿用 FQL 的教师—学生结构，从预训练时的行为覆盖和在线时的候选选择两处，为有限交互预算下的探索做了配套设计。[原文 §4.2—4.3][F6-pdf]

> 本节两部分于 2026-11-10 按 `paper-reader` 的 `overview` 模式补充解读；核对同一 ICLR 2026 正式版 PDF 的 §2、§4、§6.3、算法 1、附录 D.2 与 E.1。

#### 实验说明了什么

实验覆盖 45 个 OGBench 与 D4RL 任务，统一采用 100 万次离线更新、50 万次在线交互，并比较离线结束与在线结束的表现。表 1、图 3 显示主要增益体现在后续在线适配。评估探索效率时还应计入多候选和熵估计成本，不能把一次网络输出与一次最终决策混为一谈。[原文 §5—6、表 1、图 3][F6-pdf]

个人点评：在FQL(F3)基础上增加了一些常规手段，在离线预训练部分增加了教师的动作随机性，在在线强化学习时增加了多次选优和稳定策略熵，没什么新意

### F7. DFQL：把终点 Q 梯度变成各步速度的学习信号

**原文：** [Direct Flow Q-Learning][F7]；[本地 PDF][F7-local]。

#### 问题是怎么来的

DFQL 面向离线强化学习，研究如何直接优化一个多步 flow actor，同时避免沿整条积分链反传。它沿用行为约束 actor–critic，以状态条件速度场生成动作；不再另训 FQL 式一步学生，而是把最终动作的价值改进方向传给各个生成步骤。

设 Euler 更新为 $a_{k+1}=a_k+h v_\theta(s,a_k,\tau_k)$。如果直接对终点 $Q(s,a_K)$ 求参数梯度，早期速度的影响要乘上后续所有步骤的 Jacobian。作者将这一递归依赖视为训练不稳定的来源，希望保留多步生成，却简化其价值梯度。[原文 §3.1、式 (8)—(12)][F7-pdf]

#### 重要创新如何组成方法

先在停止整条生成链参数梯度的情况下获得 $a_0,\ldots,a_K$，只在终点计算 $g=\nabla_aQ_\phi(s,a_K)$，。随后让每一步速度朝 $g$ 调整。局部回归可以写为以 $v_\theta+h g$ 为停止梯度目标；其参数梯度等价于下面的内积目标：

$$
\mathcal L_{\mathrm{RL}}
=-\mathbb E\sum_{k=0}^{K-1}w_kh\,
\operatorname{sg}(g)^\top
v_\theta(s,\operatorname{sg}(a_k),\tau_k),
\qquad h=1/K,\quad w_k=\frac{1}{K-k}.
$$

终点动作更接近 critic 所评估的动作域，所以作者在终点取 Q 梯度，而不要求 critic 给每个半成品动作打分。由于$w_k$的存在，**越接近最终动作，权重越大**，终点 Q 梯度对这一步的优化作用越强，对应终点信号对后期细化更直接的直觉。这里被省略的是跨步状态敏感度，并非“精确 BPTT 但换了实现”；原文的小步长方向一致性分析给这种近似提供依据。[原文 §3.2、式 (13)—(18)、附录 A][F7-pdf]

为了让行为约束也覆盖同样多的生成时间，作者把普通随机时间的 BC 监督改成离散网格上的密集监督。对数据动作 $a$ 和新噪声 $z$，在直线 $a_k^{\mathrm{BC}}=(1-\tau_k)z+\tau_k a$ 上求和：

$$
\mathcal L_{\mathrm{BC}}
=\mathbb E\sum_k\|v_\theta(s,a_k^{\mathrm{BC}},\tau_k)-(a-z)\|_2^2,
\qquad
\mathcal L_{\mathrm{actor}}=\mathcal L_{\mathrm{BC}}+\alpha\mathcal L_{\mathrm{RL}}.
$$

要区分两组位置：RL 信号评估在**当前策略的生成轨迹**上，BC 信号评估在**噪声与数据的插值点**上。它们共享网络和时间网格，但提供不同监督；密集 BC 用于防止价值更新脱离行为依据。[原文 §3.3、式 (19)—(21)][F7-pdf]

#### 怎样训练和使用

从数据取转移，用多步 actor 产生下一状态动作来训练 critic；再在当前状态生成一条无长链反传的轨迹，计算终点 Q 梯度，将 RL 内积损失与密集 BC 损失一起更新 actor。执行时直接运行这个已经学入价值信息的多步 flow，不必每步额外调用 critic 做梯度引导。[原文算法 1][F7-pdf]

#### 实验说明了什么

OGBench、D4RL 的比较包含 FQL、直接 BPTT 的 FBRAC 等基线；另外把直接终点引导换回 BPTT、保持其余设置，记录最大梯度，图 3 显示 DFQL 缓解了梯度峰值。与 Q-chunking 组合的实验说明它可以作为策略提取组件使用。主要基线结果沿用 FQL 论文，受控的梯度替换实验比跨表排名更直接地支持稳定性机制。[原文 §5、表 1—2、图 3—4][F7-pdf]

#### 值得学什么

多步生成与长链参数反传可以分开设计。DFQL 提供了一个简单的逐步代理，但它仍支付多步训练采样和执行的成本。相对 FQL，应比较这些额外计算换来的任务收益，而不是预先把多步看成必然更有表达力。

个人点评：相当于flow matching 策略+离线策略梯度法，没什么新意

## 3. 从七篇论文中可以连起来的理解

### 3.1 先区分生成时间、环境时间和生成对象

这组工作连接了两个问题：怎样把噪声有效地变成一个样本，以及怎样让生成的动作带来更高回报。前者沿生成时间 $\tau$ 移动，后者沿环境时间 $h$ 累积奖励。动作的所有生成步骤可以发生在同一个环境决策时刻内；减少生成步数不会自动缩短任务的信用分配跨度。

F1、F2 改变的是有限区间运输的学习方式。F1 用两次小步构造一次大步目标，F2 从平均速度定义得到可计算的训练恒等式。它们先解决“怎样少走生成步骤”，没有同时给出行为约束、critic 学习或在线探索的完整答案。[F1 §3][F1-pdf] [F2 §4][F2-pdf]

结合 [Dreamer 4 学习心得](Dreamer_v4_learning_note.md)，还要问生成对象是什么。世界模型生成未来潜表示，少步生成主要减少想象 rollout 成本；flow actor 生成动作，少步生成主要减少决策和 actor–critic 采样成本。Dreamer 4 的 shortcut forcing 位于前一种位置，不能直接把它称作 FQL 或 FPO 式动作策略。把这些方法接入世界模型系统是进一步的系统设计问题。

### 3.2 真正的分歧是把价值信号放在哪里

| 路线与代表方法               | 生成模型承担什么职责               | 价值或 advantage 从哪里进入                 | 执行及主要计算取舍                |
| --------------------- | ------------------------ | ----------------------------------- | ------------------------ |
| FQL：行为 flow + 一步学生    | flow 学行为分布，学生学受约束的价值改进行为 | Q 梯度通过一步学生；教师输出提供蒸馏距离约束             | 一步执行；训练仍查询多步教师           |
| DFQL：多步 flow 的局部代理    | 一个 flow 同时拟合行为并学入价值方向    | 终点 Q 梯度以加权内积监督各步速度，省略跨步敏感度          | 多步执行；保留迭代过程，使用近似更新       |
| FPO／PolicyFlow：在线策略梯度 | flow 表示当前交互策略            | advantage 乘以比率代理；PolicyFlow 另约束模式覆盖 | 采样仍运行 flow；更新绕开完整轨迹参数反传  |
| FINO：为在线探索改造 FQL      | 带噪行为教师扩展覆盖，一步学生提出候选      | 保留 FQL 的 Q 更新；在线再以 Q 和熵调节候选选择       | 候选由一步 actor 生成；决策还含多候选评分 |

这个比较解释了为什么不能把全部进展归为“更快的 flow”。FQL 重新分配网络职责，DFQL 简化梯度传播，FPO 与 PolicyFlow 改造 PPO 接口，FINO 改变探索起点。它们可能组合，也可能在同一位置替代彼此，是否有益取决于具体训练图与数据设置。[F3 §3][F3-pdf] [F4 §3][F4-pdf] [F5 §4][F5-pdf] [F6 §4][F6-pdf] [F7 §3][F7-pdf]

### 3.3 一步、多模态和高回报之间需要分别建立证据

**一步网络也能产生复杂分布。** FQL 的一步学生输入随机噪声，经非线性映射后可以得到多个动作模式。因此，“一步”描述计算过程，不能据此把模型等同于单峰高斯。反过来，多步 flow 即使有较强表示能力，也可能因为价值更新或探索失败而只使用少数模式。[F3 §3][F3-pdf] [F5 §5.1][F5-pdf]

**保留模式的目的随任务变化。** 离线阶段需要表达数据中的可行动作并控制偏移；在线阶段还要决定哪些候选值得尝试。PolicyFlow 的多目标轨迹和 FINO 的在线学习曲线分别检验这两个角度。覆盖更多等价目标是一种能力证据，但一般 RL 最大化回报并不要求对所有模式均匀分配概率；如果某些模式价值更低，保留它们需要额外的探索或多样性理由。

**稳定训练也不等于无偏优化。** DFQL 明确省略跨步 Jacobian 项；FPO 和 PolicyFlow 各有不同的比率近似。它们都可能在实践中有效，但不能以“避免 BPTT”作为共同的无偏保证。[F4 §3.3—3.4][F4-pdf] [F5 §4][F5-pdf] [F7 §3.2][F7-pdf]

据此，本报告的综合判断是：值得关注的方向是**生成参数化、价值更新和行为约束的共同设计**。尚不能由这七篇不同设置的结果判定一步路线或多步路线普遍更好。

### 3.4 方法承接与比较关系应分开看

下面只将正文中明确的方法使用画为承接；将某篇放入比较表，不等于从该篇继承算法。

```mermaid
flowchart LR
    FM["条件 Flow Matching"] --> SC["F1 Shortcut：步长条件与自举"]
    FM --> MF["F2 MeanFlow：平均速度目标"]
    FM --> FQL["F3 FQL：行为 flow 与一步 actor"]
    FQL --> FINO["F6 FINO：注噪与候选探索"]
    PPO["PPO 式在线优化"] --> FPO["F4 FPO"]
    PPO --> PF["F5 PolicyFlow"]
    BRAC["行为约束 actor–critic"] --> DFQL["F7 DFQL：逐步 Q 梯度代理"]
```

MeanFlow 在相关工作中讨论 Shortcut，但其训练目标由平均速度恒等式重新构造，不应写成直接沿用 Shortcut 自举。DFQL 把 FQL 和 FBRAC 当作重要参照，改为直接更新多步速度场。PolicyFlow 与 FPO／DPPO 的关系主要是比较不同在线优化接口。[F2 §2、§4][F2-pdf] [F5 §5][F5-pdf] [F6 §4.3][F6-pdf] [F7 §3—4][F7-pdf]

## 4. 在这些理解上可以继续研究什么

以下是本报告提出的研究假设与验证思路，不属于七篇论文已经完成的结论，也不据此主张研究空白已被确认。

### 4.1 一步策略的差距来自生成拟合，还是价值提取？

FQL、DFQL 提供了两种可比较的实现：用多步教师约束一步学生、保留多步生成并改变梯度。它们之间同时变化了参数化、行为约束和优化方式，所以现有表格里的回报差异不能直接解释为“多一步生成的收益”。[F3 §3][F3-pdf] [F7 §3][F7-pdf]

**可检验假设：** 在给定计算预算下，如果一步策略能表示足够好的动作分布，差距可能主要来自价值提取或行为约束；若有效行为需要更复杂的运输映射，多步细化可能更有价值。

最小实验从状态固定、动作分布和真实奖励可直接计算的多峰任务开始，控制网络容量与调参预算，分别测行为拟合、生成动作的真实价值及优化稳定性。再在同一 OGBench 状态任务中统一 critic、奖励和数据，比较两种 actor。先固定一个 critic 检查策略提取，再让各方法联合训练，以分清 actor 接口与 actor–critic 反馈的影响。

计算应分别报告训练总时间、教师查询成本、执行延迟，并扫描步数而非只比较一个默认设置。如果步数增加仅改善分布拟合而不改善真实回报，就不足以把决策收益归因于表达能力。相同参数量和相同运行成本也不是同一协议，可分别给出两组比较。

### 4.2 终点价值信息怎样传到不同生成阶段？

DFQL 在终点求一次 Q 梯度，再按时间权重作用于各步。这使“价值如何进入生成过程”成为比单纯增减采样步数更具体的问题。[F7 §3.2][F7-pdf]

**可检验假设：** 价值引导强度同时受生成阶段和 critic 可靠性影响；对不可靠信号适度减弱引导，可能改善真实回报，但也可能妨碍跨模式改进。

最小实验固定同一行为先验和 critic，在终点梯度代理中比较固定权重、原文时间权重与可靠性调节，并增加“只匹配平均引导强度”的对照。可靠性信号可以先采用 critic ensemble 对**终点候选**的预测分歧；它只是一个待验证的代理，不应直接等同于真实价值误差。记录模式覆盖、数据附近的动作位移、预测价值与真实回报的偏差。

若收益仅来自总体引导变弱，则支持的是正则强度调整，而不是生成阶段的特殊作用。

## 5. 检索记录与本次重写范围

### 原调研的检索与筛选记录

原调研日期为 2026-11-05，正式发表窗口为 2024-11-05—2026-11-05；本文保留其中七篇选文。原记录中的检索式包括 `flow matching reinforcement learning FQL FPO`、`flow policy gradients 2026`、`one-step average velocity offline RL`、`direct flow Q-learning`、`flow matching injected noise offline-to-online`，并对 FQL 做后续引用检索。

以下保留原记录中实际发送的检索式样本；其检索／访问日期为 2026-11-05，而不是本次改写日期：

- `2026 flow matching reinforcement learning policy ICML ICLR`
- `2025 flow matching reinforcement learning FQL FPO`
- `"Mean Flows" "2025" site:proceedings.neurips.cc`
- `"One Step Diffusion via Shortcut Models" site:proceedings.iclr.cc`
- `"Flow Q-Learning" "2026" "offline" "matching"`

原调研将发现结果回到 ICLR、PMLR、NeurIPS 正式记录核对，不按搜索排序决定入选；这些查询不代表完整召回两年内全部工作。Flow-GRPO 等以图像奖励微调为主要任务的论文没有被当作机器人动作策略的直接证据；同缩写 FPO 工作按标题与作者区分。

### 2026-11-08 的实际阅读与改写

本文保留的七篇 PDF 已于该次从正式论文集链接重新下载到 `PaperNotes/papers/direction_3/`，检查每个文件可解析，并核对首页标题和作者。新下载文件的 SHA-256 均与原调研缓存中的对应 PDF 一致，因此这里使用的是同一正式版本，没有用更新预印本替换原文。

随后按 `paper-reader` 的 `reading_mode: overview` 重读核心方法与主要实验，补足输入输出、沿用组件、训练目标及各项创新的关系，重写第 2—4 节。其中重点区分了 FPO 与 PolicyFlow 的不同更新代理。

这是一组基于全文相关章节的粗略解读，未进行完整证明审计或实验复现。重要公式与判断附有原文节号、公式或图表位置。图像质量、动作分布、控制回报与在线样本效率按各自证据理解；第 4 节明确标为本报告的研究设想。

## 6. 文献身份、版本与本地阅读记录

“上线记录”一列保留原调研于 2026-11-05 记录的论文集页面元数据，不表示预印本首发日期，也不单独代表研究工作的先后顺序。会议与年份沿用第 1 节；本次 PDF 下载和重读日期均为 **2026-11-08**。页数包含参考文献与附录，阅读范围指为本次讲解核对的相关段落，不代表逐段精读。

| 编号 | 作者（完整名单见正式记录） | 原调研记录的论文集页面上线日期 | 正式版 PDF 与本次阅读范围 |
|---|---|---|---|
| [F1][F1] | Kevin Frans、Danijar Hafner、Sergey Levine、Pieter Abbeel | 2025-05-01 | [本地 PDF，17 页][F1-local]／[原始下载][F1-pdf]；§2—3、§5，重点为式 (3)—(5)、算法 1—2、图 3—4、§5.5 控制实验 |
| [F2][F2] | Zhengyang Geng 等（5 人） | 2026-04-23 | [本地 PDF，23 页][F2-local]／[原始下载][F2-pdf]；§3—5，重点为式 (3)—(12)、§4.2 guidance、表 1—2 |
| [F3][F3] | Seohong Park、Qiyang Li、Sergey Levine | 2025-10-06 | [本地 PDF，24 页][F3-local]／[原始下载][F3-pdf]；§2—3、§5，重点为式 (7)—(9)、算法 1、图 5—9 |
| [F4][F4] | David McAllister 等（8 人） | 2026-04-20 | [本地 PDF，21 页][F4-local]／[原始下载][F4-pdf]；§3—4，重点为式 (5)—(20)、算法 1、变分间隙与 Monte Carlo 估计 |
| [F5][F5] | Shunpeng Yang、Ben Liu、Hua Chen | 2026-04-20 | [本地 PDF，21 页][F5-local]／[原始下载][F5-pdf]；§3—5，重点为式 (5)—(16)、算法 1、正则近似说明、图 2—3 与 IsaacLab 对照范围 |
| [F6][F6] | Yongjae Shin、Jongseong Chae、Jongeui Park、Youngchul Sung | 2026-04-20 | [本地 PDF，27 页][F6-local]／[原始下载][F6-pdf]；§2—6，重点为式 (6)—(9)、§4.3 实现区别、算法 1、表 1、图 3 |
| [F7][F7] | Shicheng Cao 等（6 人） | 2026-09-29 | [本地 PDF，24 页][F7-local]／[原始下载][F7-pdf]；§2—5，重点为式 (11)—(21)、算法 1、近似分析文字及梯度稳定性图 3 |

正式发表身份用于确定文献和版本；方法判断依据正文机制、对照及消融。原调研缓存保留在 `C:/Users/Jacob/tmp/dreamer_survey_2026-11-05/`，本次下载核对及改写备份位于 `C:/Users/Jacob/tmp/direction_3_rewrite_2026-11-08/`。七篇解读集中保存在本文，未另建单篇笔记或概念页，也未自动更新索引或提交 Git。

[F1]: https://proceedings.iclr.cc/paper_files/paper/2025/hash/559a0998fab1d19b80e7e43a5852401c-Abstract-Conference.html
[F1-pdf]: https://proceedings.iclr.cc/paper_files/paper/2025/file/559a0998fab1d19b80e7e43a5852401c-Paper-Conference.pdf
[F2]: https://proceedings.neurips.cc/paper_files/paper/2025/hash/6d13e085b79d454da5910e4ca82a3d9d-Abstract-Conference.html
[F2-pdf]: https://proceedings.neurips.cc/paper_files/paper/2025/file/6d13e085b79d454da5910e4ca82a3d9d-Paper-Conference.pdf
[F3]: https://proceedings.mlr.press/v267/park25f.html
[F3-pdf]: https://raw.githubusercontent.com/mlresearch/v267/main/assets/park25f/park25f.pdf
[F4]: https://proceedings.iclr.cc/paper_files/paper/2026/hash/3d43cc5692bf68944ee7cd31b97d0c11-Abstract-Conference.html
[F4-pdf]: https://proceedings.iclr.cc/paper_files/paper/2026/file/3d43cc5692bf68944ee7cd31b97d0c11-Paper-Conference.pdf
[F5]: https://proceedings.iclr.cc/paper_files/paper/2026/hash/1529a05fdff470f4e7c239c80d85e28e-Abstract-Conference.html
[F5-pdf]: https://proceedings.iclr.cc/paper_files/paper/2026/file/1529a05fdff470f4e7c239c80d85e28e-Paper-Conference.pdf
[F6]: https://proceedings.iclr.cc/paper_files/paper/2026/hash/97190e9cd821aa90f41aabf2a1be63fb-Abstract-Conference.html
[F6-pdf]: https://proceedings.iclr.cc/paper_files/paper/2026/file/97190e9cd821aa90f41aabf2a1be63fb-Paper-Conference.pdf
[F7]: https://proceedings.mlr.press/v306/cao26f.html
[F7-pdf]: https://raw.githubusercontent.com/mlresearch/v306/main/assets/cao26f/cao26f.pdf

[F1-local]: ../papers/direction_3/F1_One_Step_Diffusion_via_Shortcut_Models.pdf
[F2-local]: ../papers/direction_3/F2_Mean_Flows_for_One_step_Generative_Modeling.pdf
[F3-local]: ../papers/direction_3/F3_Flow_Q_Learning.pdf
[F4-local]: ../papers/direction_3/F4_Flow_Matching_Policy_Gradients.pdf
[F5-local]: ../papers/direction_3/F5_PolicyFlow.pdf
[F6-local]: ../papers/direction_3/F6_Flow_Matching_with_Injected_Noise_for_Offline_to_Online_RL.pdf
[F7-local]: ../papers/direction_3/F7_Direct_Flow_Q_Learning.pdf
