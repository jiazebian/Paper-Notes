---
type: concept
aliases: [POMDP, 部分可观测马尔可夫决策过程]
---

# Partially Observable Markov Decision Process

## 定义
智能体无法直接观测完整环境状态，只能通过局部或噪声观测进行决策的马尔可夫决策过程扩展。

## 核心要点
1. 当前观测不足以唯一确定真实状态，历史信息因此变得重要。
2. 解决方式通常包括 belief state、recurrent policy、state estimator 或 world model。
3. 视觉 locomotion 天然是 POMDP，因为前视相机看到的是未来会踩到的地形，而非完整系统状态。

## 代表工作
- [[WMP]]: 明确把视觉四足 locomotion 建模为 POMDP，并用 RSSM 维护 latent belief state。

## 相关概念
- [[World Model]]
- [[Recurrent State-Space Model]]

