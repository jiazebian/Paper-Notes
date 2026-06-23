---
type: concept
aliases: [MoE]
---

# Mixture-of-Experts

## 定义
把多个专家子网络与一个路由器结合，只让部分专家处理当前输入的模型结构。

## 核心要点
1. 用路由机制按样本选择专家。
2. 适合多模态、多场景或多技能分布。
3. 在控制中可用于按地形、速度或任务切换子策略。

## 代表工作
- [[DreamWaQ]]: 本文未使用，但适合与其 latent terrain context 结合。

## 相关概念
- [[Implicit Terrain Imagination]]
- [[Reinforcement Learning]]

