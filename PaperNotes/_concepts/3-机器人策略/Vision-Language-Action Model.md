---
type: concept
aliases: [VLA, 视觉语言动作模型]
---

# Vision-Language-Action Model

## 定义
把视觉观测、语言指令和机器人动作放进同一个模型里的机器人策略模型。

## 数学形式
$$
\pi(a \mid o, \ell)
$$

## 核心要点
1. 输入通常包含图像、语言和机器人状态。
2. 输出可以是离散动作、连续动作或动作块。
3. 关键难点是让语言语义真正落到身体动作上。

## 代表工作
- [[PaperNotes/Embodied_AI/Pi05|Pi05]]: 用异质共训增强开放世界泛化。

## 相关概念
- [[Action Chunking]]
- [[High-Level Subtask Prediction]]