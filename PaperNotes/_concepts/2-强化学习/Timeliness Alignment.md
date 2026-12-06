---
type: concept
aliases: [时效对齐, Timeliness Alignment]
---

# Timeliness Alignment

## 定义
根据消息发送时间与当前时间的间隔对消息权重进行衰减，降低过期消息对决策的影

## 数学形式
![[PaperNotes/papers/Multi_Agent_RL/CoDe_figures/Pasted image 20260530164631.png]]
## 核心要点
1. 与意图相关性互补，解决消息是否仍然新鲜的问题。
2. 固定延迟下区分度较弱，时变延迟下更有用。

## 代表工作
- [[PaperNotes/Multi_Agent_RL/CoDe|CoDe]]: 用时间折扣进行异步通信中的二次对齐。

## 相关概念
- [[Communication Delay]]
- [[Intent Alignment]]
