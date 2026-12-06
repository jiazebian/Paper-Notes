---
type: concept
aliases: [Flash, 闪式补偿]
---

# Flash Compensation

## 定义
一次前向直接由延迟观测重建当前无延迟观测的补偿模式。

## 核心要点
1. 直接监督最终的 $T$ 步补偿目标。
2. 推理速度快、资源开销小。
3. 对训练延迟范围与历史长度更敏感。

## 代表工作
- [[PaperNotes/Multi_Agent_RL/RDC|RDC]]: 提出 Flash 与 Echo 的对照实现。

## 相关概念
- [[Delay Compensator]]
- [[Echo Compensation]]
