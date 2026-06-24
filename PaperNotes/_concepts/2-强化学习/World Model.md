---
type: concept
aliases: [世界模型, world-model]
---

# World Model

## 定义
用可学习的隐变量动力学模型去压缩历史观测与动作，并预测未来观测或状态的表征学习框架。

## 核心要点
1. 不一定用于显式规划，也可以只作为 policy 的 latent state 提供器。
2. 关键价值通常来自对部分可观测历史的压缩与 future prediction。
3. 在机器人里，world model 是否有用，往往取决于它是否抓住了控制相关而非像素级的结构。

## 代表工作
- [[WMP]]: 用 RSSM world model 压缩历史深度图和 proprioception，服务视觉四足 locomotion。

## 相关概念
- [[Recurrent State-Space Model]]
- [[Partially Observable Markov Decision Process]]

