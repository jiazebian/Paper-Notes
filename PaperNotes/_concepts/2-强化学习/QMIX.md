---
type: concept
aliases: ["Q-MIX"]
---

# QMIX

## 定义
一种合作 MARL value factorization 方法，用单调 mixing network 将局部动作价值组合成全局动作价值。

## 核心要点
1. 适合 CTDE 场景。
2. 要求全局 Q 对各局部 Q 单调。
3. 本文将 QMIX 作为无显式通信的基础 baseline 之一。

## 代表工作
- [[PaperNotes/Multi_Agent_RL/RBC|RBC]]: 使用或讨论该概念。
- [[PaperNotes/Multi_Agent_RL/GLIDE|GLIDE]]：Appendix B.1、Eq. 33–35 将潜空间补偿后的本地 feature 接入 Q head，训练 mixer 读取及时全局状态，执行只做本地合法 greedy action；Table 1 为主要合作任务对比。

## 输入与输出

各 agent 的局部历史产生各动作的 Q_i；训练时 mixer 额外读取全局状态，组合成联合动作价值 Q_tot。输出用于团队 TD 监督，执行不需要集中 mixer，只需每个本地 head 在当前允许动作中选择最大值。

## 工作机制

首先各局部网络计算动作值，之后 state-conditioned 单调 mixer 聚合联合值。单调性使局部 greedy 与所表示的联合最大化兼容。GLIDE 保留该学习接口，将局部输入换成 tokenizer 与生成器的 feature；没有把执行 actor 改成可见所有 agent 历史的集中网络。

## 数学形式与训练信号

$$
\frac{\partial Q_{\rm tot}}{\partial Q_i}\ge0,\qquad
\mathcal L_{\rm TD}=\mathbb E[(Q_{\rm tot}-y)^2].
$$

目标 y 使用团队奖励、折扣和无梯度 target 网络；GLIDE 用 online local Q 选下一合法动作，再由 target 评估，带 done mask。在线和 target 分支共享输入 mask 与生成噪声，当前生成块可收到 TD 梯度；历史生成条件被 detach。

## 变体与区别

VDN 用直接求和替代非线性单调 mixer；GLIDE Table 2 在单个任务测试这一替换。QMIX 是合作价值分解方法，不是延迟补偿方法；增加补偿也没有消除其单调表示限制。

## 假设与失效边界

适用于共享团队奖励及局部分散选动作的设置；部分联合价值关系未必能由单调分解准确表达。greedy argmax 在小 Q margin 时不连续，因而潜输入 MSE 小不能自动推出动作一致，GLIDE Appendix B.3 用 margin 条件单独讨论。

## 相关概念
- [[Multi-Agent Reinforcement Learning]]
- [[Information Delay]]
