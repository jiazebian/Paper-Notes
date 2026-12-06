---
type: concept
aliases: ["VIB", "变分信息瓶颈"]
---

# Variational Information Bottleneck

## 定义
用变分下界优化信息保留与压缩之间权衡的方法。

## 核心要点
1. RBC 用其思想解释 intent 与 action 条件互信息的下界。
2. intent loss 通过 KL 形式训练。
3. 目标是让 intent 与未来行动高度相关。

## 代表工作
- [[PaperNotes/Multi_Agent_RL/RBC|RBC]]: 使用或讨论该概念。

## 相关概念
- [[Multi-Agent Reinforcement Learning]]
- [[Information Delay]]
