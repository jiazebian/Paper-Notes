---
type: concept
aliases: ["Centralized Training Decentralized Execution", "集中训练去中心化执行"]
---

# CTDE

## 定义
训练时利用集中信息，执行时每个 agent 只依赖本地信息和可用通信的多智能体训练范式。

## 核心要点
1. 常用于合作 MARL。
2. RBC 在 CTDE 下用 mixing network 训练全局 Q 值。
3. 执行阶段每个 agent 使用本地 belief 与聚合 intent 选动作。

## 代表工作
- [[PaperNotes/Multi_Agent_RL/RBC|RBC]]: 使用或讨论该概念。

## 相关概念
- [[Multi-Agent Reinforcement Learning]]
- [[Information Delay]]
