---
type: concept
aliases: [Multi-Agent Proximal Policy Optimization, 多智能体近端策略优化]
---

# MAPPO

## 定义

MAPPO 是把 PPO 的截断策略更新用于合作型多智能体任务的 actor-critic 方法，通常采用集中 critic、分散 actor 的 CTDE 训练方式。

## 数学形式

$$
L^{\mathrm{clip}}(\theta)=
\mathbb{E}\left[\min\left(r_t(\theta)A_t,
\operatorname{clip}(r_t(\theta),1-\epsilon,1+\epsilon)A_t\right)\right].
$$

## 核心要点

1. 每个 agent 在执行时仅依赖本地可用信息。
2. 集中 critic 可利用全局状态缓解多智能体训练中的非平稳性。
3. PPO 截断目标限制单次策略更新，提升训练稳定性。

## 代表工作

- [[PaperNotes/Multi_Agent_RL/VIL2C|VIL2C]]：以 MAPPO 为动作决策主干，交替训练动作网络和通信资源网络。

## 相关概念

- [[Multi-Agent Reinforcement Learning]]
- [[Centralized Training with Decentralized Execution]]
