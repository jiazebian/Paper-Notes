---
type: concept
aliases: [Delay-aware Dec-POMDP, 延迟感知分散式部分可观测马尔可夫决策过程]
---

# Da-Dec-POMDP

## 定义

Da-Dec-POMDP 是显式把 agent 间随机通信延迟分布加入 Dec-POMDP 的多智能体决策模型。

## 数学形式

$$
G=\langle S,A,O,P,R,\Omega,N,\gamma,T\rangle,
\qquad \tau_{i,j}\sim T_{i,j}.
$$

## 核心要点

1. 局部观测可同时包含环境状态与信道状态。
2. 延迟会造成动作等待和消息过时，并改变策略诱导的有效动态。
3. 与 [[DT-Dec-POMDP]] 相比，该表述强调显式延迟分布和资源可控的点到点传输。

## 代表工作

- [[PaperNotes/Multi_Agent_RL/VIL2C|VIL2C]]：在 Da-Dec-POMDP 中通过 VoI 感知资源分配调整延迟分布。

## 相关概念

- [[Partially Observable Markov Decision Process]]
- [[Communication Delay]]
- [[DT-Dec-POMDP]]
