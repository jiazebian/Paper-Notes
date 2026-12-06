---
type: concept
aliases: ["观察延迟"]
---

# Observation Delay

## 定义
环境状态发生后，agent 延迟若干步才收到对应本地观测的现象。

## 核心要点
1. 使局部观测不能代表当前真实状态。
2. 常见补偿方式包括状态增强、RNN 记忆和预测模型。
3. 在 RBC 中由 latent projector 和 retroactive reconstruction 处理。

## 代表工作
- [[RLDelayedObservations|DelayedDreamer]]: 使用 world model latent state 和 action buffer 处理延迟观测。
- [[PaperNotes/Multi_Agent_RL/RBC|RBC]]: 使用或讨论该概念。

## 相关概念
- [[Multi-Agent Reinforcement Learning]]
- [[Information Delay]]
- [[Delayed POMDP]]
- [[World Model]]
