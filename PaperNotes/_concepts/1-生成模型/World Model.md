---
type: concept
aliases: ["World Models", "世界模型"]
---

# World Model

## 定义

学习环境 latent representation 与动力学的模型，使 agent 可以在内部状态空间中预测未来观测、奖励或 episode continuation。

## 核心要点

1. 通常包含 encoder、dynamics model、decoder / prediction heads。
2. 在 [[Model-Based Reinforcement Learning]] 中用于 imagined rollout，提高样本效率。
3. 在延迟观测问题中，world model 可以把历史观测压缩为近似 Markov 的 latent state。
4. 若 world model 与原 POMDP congruent，则可在 latent space 中构造 delayed world model。

## 代表工作

- [[RLDelayedObservations|DelayedDreamer]]: 使用 world model 将 observation delay 转换为 latent-space delayed control。

## 相关概念

- [[Dreamer]]
- [[Recurrent State-Space Model]]
- [[Model-Based Reinforcement Learning]]
- [[Partially Observable Markov Decision Process]]
