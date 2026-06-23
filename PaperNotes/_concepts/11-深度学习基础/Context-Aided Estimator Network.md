---
type: concept
aliases: [CENet]
---

# Context-Aided Estimator Network

## 定义
一种共享编码器、多头输出的估计器，同时回归身体状态并学习环境上下文 latent。

## 核心要点
1. 用历史观测编码当前状态。
2. 兼顾显式估计和隐式表征。
3. 通过重建下一观测增强时序理解。

## 代表工作
- [[DreamWaQ]]: 同时估计 body velocity 和 terrain context。

## 相关概念
- [[Asymmetric Actor-Critic]]
- [[Implicit Terrain Imagination]]

