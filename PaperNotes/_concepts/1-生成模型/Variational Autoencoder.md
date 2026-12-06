---
type: concept
aliases: ["VAE", "变分自编码器"]
---

# Variational Autoencoder

## 定义
通过变分后验、先验约束和重建损失学习随机潜变量表示的生成模型。

## 核心要点
1. RBC 用 VAE 式 posterior encoder 生成 stochastic latent。
2. 重建损失保证 latent 保留输入信息。
3. KL 损失用于对齐 posterior 与 history-only projector。

## 代表工作
- [[PaperNotes/Multi_Agent_RL/RBC|RBC]]: 使用或讨论该概念。

## 相关概念
- [[Multi-Agent Reinforcement Learning]]
- [[Information Delay]]
