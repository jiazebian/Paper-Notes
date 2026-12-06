---
type: concept
aliases: [高层子任务预测]
---

# High-Level Subtask Prediction

## 定义
机器人在执行长任务时，先预测下一步短语义任务，再生成低层动作。

## 数学形式
$$
\hat{\ell} \sim \pi_\theta(\hat{\ell}\mid o_t,\ell)
$$

## 核心要点
1. 给长程任务加入中间路标。
2. 能把语言和场景语义转换成可执行短任务。
3. 域内训练比零样本语言模型规划更可靠。

## 代表工作
- [[PaperNotes/Embodied_AI/Pi05|Pi05]]: 用同一个模型做高层子任务和低层动作推理。

## 相关概念
- [[Vision-Language-Action Model]]
- [[Action Chunking]]