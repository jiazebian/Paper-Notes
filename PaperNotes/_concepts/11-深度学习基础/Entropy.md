---
type: concept
aliases: [信息熵, Shannon Entropy]
---

# Entropy

## 定义

熵衡量离散概率分布的不确定性；分布越均匀，熵越高，决策越不确定。

## 数学形式

$$
H(P)=-\sum_a P(a)\log P(a).
$$

## 核心要点

1. 确定分布的熵为 0，$n$ 类均匀分布的熵为 $\log n$。
2. 可作为策略探索正则项，也可作为动作置信度与提前停止指标。
3. 阈值方向必须与停止不等式一起解释，不能只凭“阈值更大”判断等待长短。

## 代表工作

- [[PaperNotes/Multi_Agent_RL/VIL2C|VIL2C]]：动作分布熵低于阈值时停止接收更多消息。

## 相关概念

- [[Progressive Reception]]
- [[Attention Mechanism]]
