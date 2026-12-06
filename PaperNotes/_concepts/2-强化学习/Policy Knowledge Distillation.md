---
type: concept
aliases: [策略知识蒸馏, Policy Distillation]
---

# Policy Knowledge Distillation

## 定义
用性能更好的教师策略的动作、价值或中间表征监督学生策略，使其在受限观测下获得更稳定的优化信号。

## 数学形式

$$
\mathcal L=\alpha\mathcal L_{\mathrm{rl}}+(1-\alpha)\mathcal L_{\mathrm{kd}}.
$$

## 核心要点
1. 蒸馏目标可以包含动作分布、价值函数和隐藏表征。
2. 教师与学生输入分布需兼容，否则高质量教师也可能给出有害信号。
3. 常与强化学习目标联合优化。

## 代表工作
- [[PaperNotes/Multi_Agent_RL/RDC|RDC]]: 以低延迟教师指导补偿观测下的学生 actor 与 critic。

## 相关概念
- [[Delay Compensator]]
- [[Multi-Agent Reinforcement Learning]]
