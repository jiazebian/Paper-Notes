---
type: concept
aliases: [信息价值, VoI, Value-of-Information]
---

# Value of Information

## 定义

信息价值衡量一条信息对决策质量的边际贡献；在 [[PaperNotes/Multi_Agent_RL/VIL2C|VIL2C]] 中，它被具体定义为消息对动作分布的影响与传输延迟之比。

## 数学形式

$$
\operatorname{VoI}_{i,j}=\frac{D_{\mathrm{KL}}\left(P(a_j\mid o_j,m_i)\,\|\,P(a_j\mid o_j)\right)}{\tau_{i,j}}.
$$

## 核心要点

1. 高语义重要性和低通信延迟都会提高 VoI。
2. 具体定义依赖任务；VIL2C 使用动作分布 KL 散度，不等同于一般决策理论中的期望效用增益。
3. 发送前通常无法直接观测反事实动作分布，因此需要估计器或集中训练信号。

## 代表工作

- [[PaperNotes/Multi_Agent_RL/VIL2C|VIL2C]]：以 VoI 为带宽和功率联合分配目标，主动调整 MARL 消息延迟分布。

## 相关概念

- [[KL Divergence]]
- [[Communication Delay]]
- [[Multi-Agent Reinforcement Learning]]
