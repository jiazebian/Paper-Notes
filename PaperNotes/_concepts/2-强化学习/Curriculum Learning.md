---
type: concept
aliases: [课程学习, Curriculum]
---

# Curriculum Learning

## 定义
按照由易到难的顺序或连续退火调度训练条件，使模型逐步适应目标任务分布的训练策略。

## 核心要点
1. 可调度样本难度、输入噪声或辅助信息概率。
2. 用于避免早期不稳定输入破坏探索和收敛。
3. 调度应最终收敛到真实部署条件。

## 代表工作
- [[PaperNotes/Multi_Agent_RL/RDC|RDC]]: 从无延迟真值输入线性退火至补偿观测输入。

## 相关概念
- [[Policy Knowledge Distillation]]
- [[Observation Delay]]
