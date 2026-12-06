---
type: concept
aliases: [去中心化随机个体延迟部分可观测马尔可夫决策过程, Decentralized Stochastic Individual Delay POMDP]
---

# DSID-POMDP

## 定义
将每个 agent 对每个实体的随机、异步观测延迟显式纳入状态与观测函数的 [[Delayed POMDP]]。

## 数学形式

$$
\mathrm{DSID\text{-}POMDP}=(\mathcal I,\mathcal X,\mathcal A,\mathcal Z,\mathcal D,\mathcal P_D,\mathcal R_D,\mathcal O_D).
$$

## 核心要点
1. 扩展状态保存当前及最多 $T$ 个历史状态。
2. $d^{ij}$ 是 agent $i$ 对实体 $j$ 的单独延迟变量。
3. 假设实体对外信息相互独立，故观测可按实体因式分解。

## 代表工作
- [[PaperNotes/Multi_Agent_RL/RDC|RDC]]: 提出该定义并用于随机观测延迟下的 MARL。

## 相关概念
- [[Delayed POMDP]]
- [[Observation Delay]]
- [[Multi-Agent Reinforcement Learning]]
