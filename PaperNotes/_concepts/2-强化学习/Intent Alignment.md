---
type: concept
aliases: [意图对齐, Intent Alignment]
---

# Intent Alignment

## 定义
用接收方和发送方的意图表示计算消息相关性，从多源消息中选择更符合当前协作需求的信息。

## 数学形式
$$\alpha_{i,j}=\mathrm{softmax}_j\left(\frac{e_iW^Q(e_jW^K)^\top}{\sqrt{d_k}}\right)$$

## 核心要点
1. 接收方意图作为 query，发送方意图作为 key。
2. 解决的是消息是否与当前协作目标相关的问题。

## 代表工作
- [[PaperNotes/Multi_Agent_RL/CoDe|CoDe]]: 将意图对齐作为异步消息融合的第一层筛选。

## 相关概念
- [[Attention Mechanism]]
- [[Timeliness Alignment]]
