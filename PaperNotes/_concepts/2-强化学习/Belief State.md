---
type: concept
aliases: ["信念状态"]
---

# Belief State

## 定义
在部分可观测环境中，agent 根据历史观测、动作和消息形成的对当前隐藏状态的内部估计。

## 核心要点
1. 理想 belief 应接近当前真实状态的充分统计量。
2. 延迟会让 belief 基于过期信息构造，从而破坏 Markov property。
3. RBC 将 belief 表示为 deterministic hidden state 与 stochastic latent 的组合。

## 代表工作
- [[PaperNotes/Multi_Agent_RL/RBC|RBC]]: 使用或讨论该概念。

## 相关概念
- [[Multi-Agent Reinforcement Learning]]
- [[Information Delay]]
