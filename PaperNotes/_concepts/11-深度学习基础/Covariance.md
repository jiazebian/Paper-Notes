---
type: concept
aliases: [协方差]
---

# Covariance

## 定义

协方差衡量两个随机变量相对各自均值共同变化的方向与强度。

## 数学形式

$$
\operatorname{Cov}(X,Y)=
\mathbb{E}\left[(X-\mathbb{E}X)(Y-\mathbb{E}Y)\right].
$$

## 核心要点

1. 正协方差表示两个随机变量倾向同向变化，但不代表因果关系。
2. 任一变量为常数时，协方差必为 0。
3. 协方差受变量尺度影响，比较线性相关强弱时通常使用相关系数。

## 代表工作

- [[PaperNotes/Multi_Agent_RL/VIL2C|VIL2C]]：用奖励与指数延迟折扣的协方差表达延迟重分配的累计回报差。

## 相关概念

- [[Communication Delay]]
- [[Value of Information]]
