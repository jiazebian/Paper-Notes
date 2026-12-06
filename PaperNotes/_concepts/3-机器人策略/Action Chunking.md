---
type: concept
aliases: [动作块]
---

# Action Chunking

## 定义
一次预测未来一小段动作，而不是每个控制步单独预测一个动作。

## 数学形式
$$
a_{t:t+H} = (a_t, a_{t+1}, \ldots, a_{t+H})
$$

## 核心要点
1. 能降低逐步预测带来的抖动。
2. 适合高频机器人控制。
3. 常和 diffusion 或 flow matching 动作头结合。

## 代表工作
- [[PaperNotes/Embodied_AI/Pi05|Pi05]]: 用动作块控制双臂移动操作平台。

## 相关概念
- [[Flow Matching]]
- [[Vision-Language-Action Model]]