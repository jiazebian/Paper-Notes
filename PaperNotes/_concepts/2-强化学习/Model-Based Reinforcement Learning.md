---
type: concept
aliases: ["MBRL", "Model-Based RL", "基于模型的强化学习"]
---

# Model-Based Reinforcement Learning

## 定义

学习或使用环境模型来辅助策略优化的强化学习范式。环境模型可以用于规划、imagined rollout、数据增强或价值估计。

## 核心要点

1. 相比 model-free RL，通常更强调样本效率。
2. 难点在于模型误差会在多步 rollout 中累积。
3. [[Dreamer]] 通过 latent-space world model 在想象轨迹上训练 actor-critic。
4. 在 [[Observation Delay]] 下，模型误差和延迟补偿会耦合，长延迟尤其容易放大 rollout 偏差。

## 代表工作

- [[RLDelayedObservations|DelayedDreamer]]: 将 Dreamer-V3 适配到 delayed observation continuous control。

## 相关概念

- [[World Model]]
- [[Dreamer]]
- [[Recurrent State-Space Model]]
- [[Observation Delay]]
