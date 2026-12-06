---
type: concept
aliases: [异步通信, Asynchronous Communication]
---

# Asynchronous Communication

## 定义
多智能体系统中消息跨越一个或多个决策间隔才到达，导致接收方在当前时刻使用来自过去不同时间点的信息。

## 数学形式
$$d_{i,j}^t > 0$$

## 核心要点
1. 消息语义可能因环境和队友状态变化而过期。
2. 固定延迟会让消息同步过时，时变延迟会让消息来源时间不一致。

## 代表工作
- [[PaperNotes/Multi_Agent_RL/CoDe|CoDe]]: 将跨决策间隔通信延迟定义为异步通信，并提出双重对齐机制。

## 相关概念
- [[Communication Delay]]
- [[Timeliness Alignment]]
