---
type: concept
aliases: [A2C asymmetry]
---

# Asymmetric Actor-Critic

## 定义
训练时让 critic 使用更强的 privileged observations，actor 只使用部署时可得的弱观测。

## 核心要点
1. 训练和部署的信息不对称。
2. critic 提供更强监督信号。
3. 常用于机器人 sim-to-real 和部分可观测任务。

## 代表工作
- [[DreamWaQ]]: actor 用 proprioception，critic 用 privileged state。

## 相关概念
- [[Teacher-Student Learning]]
- [[Reinforcement Learning]]

