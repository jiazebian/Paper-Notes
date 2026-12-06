---
type: concept
aliases: [Echo, 回声补偿, 自回归延迟补偿]
---

# Echo Compensation

## 定义
逐步预测下一时刻观测、再将预测结果作为后续输入的自回归延迟补偿模式。

## 核心要点
1. 对每个补偿步施加重建监督。
2. 更符合从陈旧信息推进到当前时刻的过程。
3. 泛化到未知或变化延迟时通常更稳健，但推理更慢。

## 代表工作
- [[PaperNotes/Multi_Agent_RL/RDC|RDC]]: 将 Echo 实现为带掩码的序列补偿器。

## 相关概念
- [[Delay Compensator]]
- [[Flash Compensation]]
