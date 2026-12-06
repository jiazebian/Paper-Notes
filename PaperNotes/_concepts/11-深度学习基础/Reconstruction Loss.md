---
type: concept
aliases: ["重建损失"]
---

# Reconstruction Loss

## 定义
要求模型从 latent 或隐表示恢复输入数据的训练损失。

## 核心要点
1. RBC 用负对数似然重建输入 x_i,t。
2. 该损失迫使 stochastic latent 保留当前观测和消息中的有效信息。
3. 消融中去掉相关 loss 会削弱延迟鲁棒性。

## 代表工作
- [[PaperNotes/Multi_Agent_RL/RBC|RBC]]: 使用或讨论该概念。

## 相关概念
- [[Multi-Agent Reinforcement Learning]]
- [[Information Delay]]
