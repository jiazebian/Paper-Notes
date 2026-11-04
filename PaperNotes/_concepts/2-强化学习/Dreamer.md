---
type: concept
aliases: ["Dreamer-V3", "DreamerV3"]
---

# Dreamer

## 定义

基于 [[World Model]] 的 model-based reinforcement learning 框架，通过学习 latent dynamics，在想象轨迹上训练 actor-critic。

## 核心要点

1. 使用 [[Recurrent State-Space Model]] 维护 latent state $m_t=[h_t,z_t]$。
2. world model 学习观测、奖励和 continuation 的预测。
3. actor-critic 不直接在真实环境中 rollout，而是在 learned latent dynamics 中进行 behavior learning。
4. 在 delayed observation setting 中，可以把 delayed latent state 与 action buffer 作为 actor 输入。

## 代表工作

- [[RLDelayedObservations|DelayedDreamer]]: 以 Dreamer-V3 为 backbone，比较 Extended、Memoryless、Latent 和 Agnostic 四种延迟适配策略。

## 相关概念

- [[World Model]]
- [[Recurrent State-Space Model]]
- [[Model-Based Reinforcement Learning]]
- [[Observation Delay]]
