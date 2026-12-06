---
type: concept
aliases: ["POMDP", "部分可观测马尔可夫决策过程"]
---

# Partially Observable Markov Decision Process

## 定义
agent 无法直接观测完整环境状态，只能基于局部观测和历史推断隐藏状态的序列决策模型。

## 核心要点
1. 多智能体局部可观测任务常可看作 POMDP 或 Dec-POMDP 的扩展。
2. belief state 是 POMDP 中用于概括历史信息的核心对象。
3. RBC 讨论的延迟会进一步破坏 belief state 对当前状态的充分性。

## 代表工作
- [[RLDelayedObservations|DelayedDreamer]]: 将观测延迟建模为结构化 POMDP，并通过 world model 转换到 latent delayed MDP。
- [[PaperNotes/Multi_Agent_RL/RBC|RBC]]: 使用或讨论该概念。

## 相关概念
- [[Belief State]]
- [[Information Delay]]
