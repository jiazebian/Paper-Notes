---
type: concept
aliases: [terrain imagination]
---

# Implicit Terrain Imagination

## 定义
不显式建地图，而是让策略或编码器从 proprioception 中隐式恢复地形属性的能力。

## 核心要点
1. 重点是 latent terrain representation。
2. 可以帮助 blind locomotion 处理复杂地面。
3. 通常依赖时序观测和辅助估计目标。

## 代表工作
- [[DreamWaQ]]: 通过 CENet 隐式推断 height map、friction、obstacle 等信息。

## 相关概念
- [[Proprioception]]
- [[Quadrupedal Locomotion]]
- [[Context-Aided Estimator Network]]

