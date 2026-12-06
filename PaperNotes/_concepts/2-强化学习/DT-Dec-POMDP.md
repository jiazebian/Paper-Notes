---
type: concept
aliases: [Delay-Tolerant Dec-POMDP, 延迟容忍 Dec-POMDP]
---

# DT-Dec-POMDP

## 定义
在 Dec-POMDP 中加入消息传递机制和通信延迟变量，用于描述异步通信下的多智能体决策过程。

## 数学形式
$$\left\langle \mathcal{N},\mathcal{S},\Omega,\mathcal{O},\mathcal{A},\mathcal{R},\mathcal{P},\gamma,\mathcal{M},\mathcal{D}\right\rangle$$

## 核心要点
1. $\mathcal{M}$ 表示 agent 间点对点消息传递。
2. $\mathcal{D}$ 表示固定或时变通信延迟。

## 代表工作
- [[PaperNotes/Multi_Agent_RL/CoDe|CoDe]]: 用 DT-Dec-POMDP 形式化通信延迟下的 MARL。

## 相关概念
- [[DDec-POMDP]]
- [[Communication Delay]]
