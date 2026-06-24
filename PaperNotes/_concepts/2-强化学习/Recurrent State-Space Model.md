---
type: concept
aliases: [RSSM]
---

# Recurrent State-Space Model

## 定义
一种结合确定性 recurrent state 与随机 latent state 的序列世界模型，常用于部分可观测环境中的观测重建与未来预测。

## 核心要点
1. 常同时维护 deterministic state $h_t$ 和 stochastic state $z_t$。
2. 通过 posterior / prior 对齐，让模型在看不到当前观测时也能做 open-loop prediction。
3. 是 Dreamer 系方法和不少机器人 world model 的标准骨架。

## 代表工作
- [[WMP]]: 用 RSSM 处理深度图和 proprioception，作为视觉 locomotion 的感知压缩器。

## 相关概念
- [[World Model]]
- [[Partially Observable Markov Decision Process]]

