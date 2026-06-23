---
type: concept
aliases: [AdaBoot]
---

# Adaptive Bootstrapping

## 定义
根据训练稳定性自适应决定是否从 estimator / teacher 进行 bootstrapping 的训练策略。

## 核心要点
1. 不是固定概率 bootstrapping。
2. 用稳定性指标抑制早期噪声。
3. 目标是减少 estimator 误导 policy 的风险。

## 代表工作
- [[DreamWaQ]]: 用 reward CV 决定 bootstrapping 概率。

## 相关概念
- [[Teacher-Student Learning]]
- [[Reinforcement Learning]]

