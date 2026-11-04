---
type: concept
aliases: ["DMDP", "Delayed Markov Decision Process", "延迟MDP"]
---

# Delayed MDP

## 定义

带延迟信息的 Markov Decision Process。完全可观测情形下，可通过把最近可见状态和延迟期间动作拼接成 extended state 来恢复 Markov 性。

## 核心要点

1. 常见 extended state 为 $x_t=(s_{t-d},a_{t-d},\ldots,a_{t-1})$。
2. 延迟越长，action buffer 越长，策略输入维度也越高。
3. 在 latent-space delayed control 中，可用 $m_{t-d}$ 替代真实状态 $s_{t-d}$。
4. 对 POMDP 来说，关键是先学习近似 Markov 的 belief / latent state。

## 代表工作

- [[RLDelayedObservations|DelayedDreamer]]: 使用 Dreamer latent state 构造 delayed MDP，并比较 Extended actor 与 Latent actor。

## 相关概念

- [[Delayed POMDP]]
- [[Observation Delay]]
- [[World Model]]
- [[Model-Based Reinforcement Learning]]
