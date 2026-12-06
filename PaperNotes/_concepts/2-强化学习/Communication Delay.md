---
type: concept
aliases: ["通信延迟"]
---

# Communication Delay

## 定义
队友消息从发送到被接收之间存在时间滞后的现象。

## 核心要点
1. 会导致 agent 依赖过时的队友状态或意图。
2. 如果消息源头观测也过期，会与 observation delay 叠加成 information delay。
3. RBC 用 intent reconstruction 和 attention aggregation 缓解。

## 代表工作
- [[PaperNotes/Multi_Agent_RL/RBC|RBC]]: 使用或讨论该概念。

## 相关概念
- [[Multi-Agent Reinforcement Learning]]
- [[Information Delay]]
