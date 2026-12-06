---
type: concept
aliases: ["回滚重建"]
---

# Retroactive Reconstruction

## 定义
当延迟信息到达后，从其生成时刻恢复历史信念状态并重新 rollout 后续潜在轨迹的补偿机制。

## 核心要点
1. 不是简单把迟到信息拼到当前输入，而是修正过去几步的 belief 轨迹。
2. 已到达信息使用 posterior encoder，仍未到达信息使用 projector。
3. 是 RBC 区分于普通预测式 delay compensation 的关键。

## 代表工作
- [[PaperNotes/Multi_Agent_RL/RBC|RBC]]: 使用或讨论该概念。

## 相关概念
- [[Multi-Agent Reinforcement Learning]]
- [[Information Delay]]
