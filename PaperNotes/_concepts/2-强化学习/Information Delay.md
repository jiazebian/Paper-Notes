---
type: concept
aliases: ["信息延迟", "Composite Delay"]
---

# Information Delay

## 定义
观察延迟与通信延迟耦合后形成的复合滞后，消息可能既传输延迟，又由过期观测生成。

## 核心要点
1. 比单独 observation delay 或 communication delay 更破坏 belief state 的实时性。
2. 会使 agent 基于 delay-contaminated trajectory 构造 belief。
3. RBC 的主要目标就是补偿 information delay。

## 代表工作
- [[PaperNotes/Multi_Agent_RL/RBC|RBC]]: 使用或讨论该概念。

## 相关概念
- [[Multi-Agent Reinforcement Learning]]
- [[Information Delay]]
