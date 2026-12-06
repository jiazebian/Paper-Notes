---
type: concept
aliases: ["Kullback-Leibler Divergence", "KL散度"]
---

# KL Divergence

## 定义
衡量两个概率分布差异的非对称散度。

## 核心要点
1. RBC 用 KL 对齐 posterior latent 与 projector prior。
2. RBC 也用 KL 对齐 action-conditioned intent posterior 与 belief-conditioned intent prior。
3. KL 项决定了 latent 与 intent 的概率建模质量。

## 代表工作
- [[PaperNotes/Multi_Agent_RL/RBC|RBC]]: 使用或讨论该概念。

## 相关概念
- [[Multi-Agent Reinforcement Learning]]
- [[Information Delay]]
