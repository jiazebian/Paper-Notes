---
type: concept
aliases: [VDN, 价值分解网络]
---

# Value Decomposition Network

## 定义
将团队价值函数表示为各 agent 局部 action-value 之和的值函数分解 MARL 方法。

## 数学形式

$$
Q_{\mathrm{total}}(\mathbf{s},\mathbf{u})=\sum_i Q_i(\tau_i,u_i).
$$

## 核心要点
1. 训练时共同优化团队回报。
2. 执行时每个 agent 可独立最大化局部 $Q_i$。
3. 表达能力弱于带单调 mixing network 的 [[QMIX]]。

## 代表工作
- [[PaperNotes/Multi_Agent_RL/RDC|RDC]]: 以 FT-VDN 验证框架不依赖 actor-critic。

## 相关概念
- [[QMIX]]
- [[Multi-Agent Reinforcement Learning]]
