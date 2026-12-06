---
type: concept
aliases: ["RC", "回溯单元"]
---

# Retroactive Cell

## 定义
RBC 中用于在输入延迟时根据历史隐藏状态预测当前潜变量，并在迟到信息到达后参与多步重建的模块。

## 核心要点
1. 训练时用 KL 约束 projector 接近完整输入 posterior。
2. 执行时当前输入缺失则采样替代 latent。
3. 在 retroactive reconstruction 中递推更新延迟区间内的 latent trajectory。

## 代表工作
- [[PaperNotes/Multi_Agent_RL/RBC|RBC]]: 使用或讨论该概念。

## 相关概念
- [[Belief State]]
- [[Information Delay]]
