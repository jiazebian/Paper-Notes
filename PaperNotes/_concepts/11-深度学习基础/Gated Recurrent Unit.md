---
type: concept
aliases: ["GRU"]
---

# Gated Recurrent Unit

## 定义
一种门控循环神经网络单元，用更新门和重置门维护序列隐藏状态。

## 核心要点
1. RBC 用 GRU 更新 deterministic hidden state。
2. GRU 输入包括上一 latent 和上一动作。
3. 它为 retroactive rollout 提供时序记忆。

## 代表工作
- [[PaperNotes/Multi_Agent_RL/RBC|RBC]]: 使用或讨论该概念。

## 相关概念
- [[Multi-Agent Reinforcement Learning]]
- [[Information Delay]]
