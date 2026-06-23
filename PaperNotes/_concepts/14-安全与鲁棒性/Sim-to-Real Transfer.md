---
type: concept
aliases: [sim2real]
---

# Sim-to-Real Transfer

## 定义
把仿真中训练得到的模型稳定迁移到真实机器人上的方法与评估问题。

## 核心要点
1. 核心矛盾是仿真与真实动力学不一致。
2. 常用方法包括域随机化、估计器辅助和鲁棒策略学习。
3. 真机长时程表现比单次 demo 更有说服力。

## 代表工作
- [[DreamWaQ]]: 零样本迁移到 Unitree A1，并完成户外长距离行走。

## 相关概念
- [[Domain Randomization]]
- [[Quadrupedal Locomotion]]

