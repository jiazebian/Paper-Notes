---
type: concept
aliases: [Transformer 网络, 注意力模型]
---

# Transformer

## 定义
以自注意力为核心、在序列元素间直接建模依赖关系的神经网络架构。

## 核心要点
1. 可通过注意力聚合长距离历史信息。
2. 支持 encoder、decoder 和 encoder-decoder 结构。
3. 计算随序列长度的平方增长，需权衡上下文长度和成本。

## 代表工作
- [[PaperNotes/Multi_Agent_RL/RDC|RDC]]: 用单层 encoder-decoder Transformer 作为观测补偿器，并通常优于 GRU 版本。

## 相关概念
- [[Gated Recurrent Unit]]
- [[Delay Compensator]]
