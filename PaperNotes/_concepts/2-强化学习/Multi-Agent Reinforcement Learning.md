---
type: concept
aliases: ["MARL", "多智能体强化学习"]
---

# Multi-Agent Reinforcement Learning

## 定义
多个 agent 在共享环境中通过局部观测、通信或集中训练学习协作或竞争策略的强化学习范式。

## 核心要点
1. 多个 agent 的策略相互影响，环境对单个 agent 来说通常非平稳。
2. 合作 MARL 常使用 CTDE，在训练时使用全局信息，在执行时只使用本地信息。
3. RBC 将 MARL 中的通信和观察延迟作为核心鲁棒性问题。

## 代表工作
- [[PaperNotes/Multi_Agent_RL/RBC|RBC]]: 使用或讨论该概念。

## 相关概念
- [[Multi-Agent Reinforcement Learning]]
- [[Information Delay]]
