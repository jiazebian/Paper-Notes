---
type: concept
aliases: ["意图推断"]
---

# Intent Inference

## 定义
从 agent 的 belief 与实际动作中反推短期行动意图，并约束生成 intent 与未来行动相关的机制。

## 核心要点
1. 用于让通信内容表达短期计划，而不只是观测特征。
2. RBC 用 KL loss 对齐 posterior intent 与 prior intent。
3. 消融实验显示 intent loss 对延迟场景性能影响最大。

## 代表工作
- [[PaperNotes/Multi_Agent_RL/RBC|RBC]]: 使用或讨论该概念。

## 相关概念
- [[Multi-Agent Reinforcement Learning]]
- [[Information Delay]]
