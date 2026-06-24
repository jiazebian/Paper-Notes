---
type: concept
aliases: [ROA, online adaptation with regularization]
---

# Regularized Online Adaptation

## 定义
一种在策略执行过程中用历史观测在线估计环境或动力学隐变量，并通过正则化让估计器与策略稳定协同训练的适应方法。

## 核心要点
1. 本质上是在部分可观测环境里，让策略从短时历史恢复“当前环境状态”。
2. 相比单纯 teacher-student 蒸馏，它更强调部署时持续在线适应，而不是一次性离线压缩。
3. 成败关键在于估计器误差不能把策略带崩，因此常需要结构约束、正则项或 curriculum。

## 代表工作
- [[ExtremeParkour]]: 在 phase 1 中用 ROA 估计环境属性，帮助 teacher 策略适应复杂 parkour 地形。

## 相关概念
- [[Teacher-Student Learning]]
- [[Proprioception]]
