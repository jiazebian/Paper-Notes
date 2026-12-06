---
type: concept
aliases: [延迟对齐评论家, Delay-Reconciled Training]
---

# Delay-Reconciled Critic

## 定义
在训练期给 critic 使用与奖励时间对齐、质量更高的无延迟状态，而部署 actor 只使用可得观测的训练策略。

## 核心要点
1. 解决延迟观测和即时奖励导致的信用分配错配。
2. 依赖 [[Centralized Training with Decentralized Execution]]，推理时不需要 critic。
3. 不替代观测补偿，通常需与补偿器和 actor 训练协同。

## 代表工作
- [[PaperNotes/Multi_Agent_RL/RDC|RDC]]: 将其作为四个核心模块之一。

## 相关概念
- [[Observation Delay]]
- [[Centralized Training with Decentralized Execution]]
