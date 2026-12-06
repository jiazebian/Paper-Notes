---
type: concept
aliases: ["注意力机制"]
---

# Attention Mechanism

## 定义
通过 query-key-value 相似度为不同输入分配权重并聚合信息的神经网络机制。

## 核心要点
1. RBC 用本地 intent 作为 query，队友 intent 作为 key/value。
2. attention 权重用于选择更相关的队友意图。
3. 在延迟通信下帮助减少目标冲突和行动不同步。

## 代表工作
- [[PaperNotes/Multi_Agent_RL/RBC|RBC]]: 使用或讨论该概念。

## 相关概念
- [[Multi-Agent Reinforcement Learning]]
- [[Information Delay]]
