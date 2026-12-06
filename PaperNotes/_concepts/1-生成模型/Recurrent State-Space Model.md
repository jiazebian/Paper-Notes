---
type: concept
aliases: ["RSSM", "循环状态空间模型"]
---

# Recurrent State-Space Model

## 定义
将确定性 recurrent hidden state 与随机 latent state 结合，用于建模序列动力学的状态空间模型。

## 核心要点
1. 常见于 world model 和 latent dynamics 学习。
2. RBC 借鉴 RSSM，用 GRU 更新 deterministic state，并采样 stochastic latent。
3. 适合在延迟观测缺失时做 latent rollout。

## 代表工作
- [[RLDelayedObservations|DelayedDreamer]]: 使用 Dreamer RSSM 在 latent space 中处理延迟观测。
- [[PaperNotes/Multi_Agent_RL/RBC|RBC]]: 使用或讨论该概念。

## 相关概念
- [[Multi-Agent Reinforcement Learning]]
- [[Information Delay]]
- [[World Model]]
- [[Dreamer]]
