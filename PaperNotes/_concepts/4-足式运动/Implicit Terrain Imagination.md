---
type: concept
aliases: [terrain imagination]
---

# Implicit Terrain Imagination

> [!note]
> 这是一张概念笔记，不是论文笔记。它用来解释 “Implicit Terrain Imagination” 这个术语，并链接到采用该思想的代表工作。

## 定义
不显式建地图，而是让策略或编码器从 proprioception 中隐式恢复地形属性的能力。

## 核心要点
1. 重点是 latent terrain representation。
2. 可以帮助 blind locomotion 处理复杂地面。
3. 通常依赖时序观测和辅助估计目标。

## 代表工作
- [[DreamWaQ]]: 通过 CENet 隐式推断 height map、friction、obstacle 等信息。

## 相关论文笔记
- [[DreamWaQ]]：当前知识库里最直接对应这个概念的论文笔记。

## 相关概念
- [[Proprioception]]
- [[Quadrupedal Locomotion]]
- [[Context-Aided Estimator Network]]
