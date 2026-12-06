---
type: concept
aliases: [KKT Conditions, KKT 条件, Karush-Kuhn-Tucker 条件]
---

# Karush-Kuhn-Tucker Conditions

## 定义

KKT 条件是在适当约束资格条件下，带不等式约束的可微优化问题取得局部最优解所必须满足的一阶条件；凸问题中常可成为充分条件。

## 数学形式

$$
\nabla_x\mathcal{L}(x,\lambda,\nu)=0,
\quad g_i(x)\le0,
\quad \lambda_i\ge0,
\quad \lambda_i g_i(x)=0.
$$

## 核心要点

1. 包含平稳性、原始可行性、对偶可行性和互补松弛。
2. 非凸问题中满足 KKT 不自动保证全局最优。
3. 结论依赖约束资格条件，推导时需要明确目标和约束的正则性。

## 代表工作

- [[PaperNotes/Multi_Agent_RL/VIL2C|VIL2C]]：用 KKT 条件分析 VoI 感知带宽和功率分配。

## 相关概念

- [[Value of Information]]
- [[Wireless Communication]]
