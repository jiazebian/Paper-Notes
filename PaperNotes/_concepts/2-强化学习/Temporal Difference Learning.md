---
type: concept
aliases: [TD Learning, 时序差分学习, Temporal Difference Learning]
---

# Temporal Difference Learning

## 定义
通过当前估计和 bootstrap 目标之间的时序差分误差学习价值函数的方法。

## 数学形式
$$\mathcal{L}_{TD}=\left(r+\gamma V(s')-V(s)\right)^2$$

## 核心要点
1. 不需要等待完整回报即可更新价值估计。
2. 是 Q-learning、QMIX 等值函数方法的基础。

## 代表工作
- [[PaperNotes/Multi_Agent_RL/CoDe|CoDe]]: 总损失中使用基于 $Q_{tot}$ 的标准 TD 损失作为 RL 主目标。

## 相关概念
- [[QMIX]]
- [[Multi-Agent Reinforcement Learning]]
