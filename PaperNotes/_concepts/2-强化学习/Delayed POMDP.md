---
type: concept
aliases: ["DPOMDP", "Delayed Partially Observable Markov Decision Process", "延迟POMDP"]
---

# Delayed POMDP

## 定义

带观测延迟的 [[Partially Observable Markov Decision Process]]，agent 在时刻 $t$ 不能直接接收当前观测，而是接收 $o_{t-d}$ 和 $r_{t-d}$。

## 核心要点

1. 可以写作 $\langle P_o, D\rangle$，其中 $D$ 是观测延迟分布。
2. 固定延迟 $d$ 下，agent 的可用信息天然滞后于真实环境状态。
3. 可被视为结构化 POMDP，但直接按普通 POMDP 学习会浪费延迟结构。
4. [[World Model]] 可把 DPOMDP 转换成 latent-space [[Delayed MDP]]。

## 代表工作

- [[RLDelayedObservations|DelayedDreamer]]: 定义 delayed POMDP，并证明 congruent world model 可诱导 delayed world model。

## 相关概念

- [[Observation Delay]]
- [[Delayed MDP]]
- [[World Model]]
- [[Partially Observable Markov Decision Process]]
