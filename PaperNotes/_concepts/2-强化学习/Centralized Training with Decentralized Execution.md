---
type: concept
aliases: [CTDE, 集中训练分散执行]
---

# Centralized Training with Decentralized Execution

## 定义
训练阶段可使用全局状态或其它 agent 信息，部署阶段每个 agent 只根据自身可得局部信息独立决策的 MARL 范式。

## 核心要点
1. 用训练期额外信息改善价值估计和信用分配。
2. 不改变部署期的局部观测约束。
3. 常见于 QMIX、MADDPG 等方法。

## 代表工作
- [[PaperNotes/Multi_Agent_RL/RDC|RDC]]: 以无延迟全局状态训练 delay-reconciled critic。

## 相关概念
- [[Multi-Agent Reinforcement Learning]]
- [[QMIX]]
