---
type: concept
aliases: [无线通信, Wireless Channel Model]
---

# Wireless Communication

## 定义

无线通信通过共享电磁频谱传输信息，其点到点速率受带宽、发射功率、噪声和传播路径损耗共同影响。

## 数学形式

$$
R=B\log_2\left(1+\frac{P}{10^{PL/10}BN_0}\right).
$$

## 核心要点

1. 增加带宽或功率通常能提高速率、降低固定长度消息的传输时间。
2. 距离、遮挡与环境路径损耗会降低接收信噪比。
3. 多链路共享预算时需要资源分配，且吞吐量最优不一定等同于任务效用最优。

## 代表工作

- [[PaperNotes/Multi_Agent_RL/VIL2C|VIL2C]]：依据消息 VoI 联合分配 MARL agent 的带宽和功率。

## 相关概念

- [[Communication Delay]]
- [[Value of Information]]
