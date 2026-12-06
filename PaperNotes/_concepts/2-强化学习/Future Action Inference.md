---
type: concept
aliases: [未来动作推断, Future Action Inference]
---

# Future Action Inference

## 定义
通过从当前隐变量预测未来动作序列，迫使表示编码 agent 的未来行为趋势。

## 数学形式
![[PaperNotes/papers/Multi_Agent_RL/CoDe_figures/Pasted image 20260530163617.png]]
## 核心要点
1. 可作为意图表示的辅助监督信号。
2. 在通信延迟中，未来趋势比瞬时状态更不容易过期。

## 代表工作
- [[PaperNotes/Multi_Agent_RL/CoDe|CoDe]]: 用未来动作推断训练通信意图。

## 相关概念
- [[Intent Inference]]
- [[Gated Recurrent Unit]]
