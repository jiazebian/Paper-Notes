---
title: "Reinforcement Learning from Delayed Observations via World Models"
method_name: "RLDelayedObservations"
aliases: ["DelayedDreamer", "Reinforcement Learning from Delayed Observations via World Models"]
authors:
  - Armin Karamzade
  - Kyungmin Kim
  - Montek Kalsi
  - Roy Fox
year: 2024
venue: arXiv
tags:
  - reinforcement-learning
  - observation-delay
  - world-model
  - model-based-rl
  - pomdp
  - dreamer
zotero_collection: PaperNotes
image_source: local
arxiv_html: https://arxiv.org/html/2403.12309
created: 2026-06-22
pdf: "[[assets/pdfs/Reinforcement Learning from Delayed Observations.pdf|PDF]]"
code: https://github.com/indylab/DelayedDreamer
---

# 论文笔记：RLDelayedObservations

> 完整标题：Reinforcement Learning from Delayed Observations via World Models

## 元信息

| 项目 | 内容 |
| --- | --- |
| 作者 | Armin Karamzade, Kyungmin Kim, Montek Kalsi, Roy Fox |
| 机构 | University of California, Irvine |
| arXiv | https://arxiv.org/abs/2403.12309 |
| 代码 | https://github.com/indylab/DelayedDreamer |
| 本地 PDF | [[assets/pdfs/Reinforcement Learning from Delayed Observations.pdf]] |
| 主题 | [[Observation Delay]]、[[World Model]]、[[Dreamer]]、[[Partially Observable Markov Decision Process]] |
| 主要证据 | Sec. 3-4 方法与命题；Fig. 1-4；Table 1-3；Appendix Fig. 5-7 |

---

## 一句话总结

> DelayedDreamer 把观测延迟问题转到 [[World Model]] 的 latent state 中处理：先用 Dreamer 学到近似 Markov 的 latent 动力学，再用 extended latent state 或 latent rollout 让策略在看不到当前观测时仍能决策。

---

## 核心贡献

1. **把延迟观测正式放进 [[Partially Observable Markov Decision Process|POMDP]] 框架**：论文定义 [[Delayed POMDP]]，强调真实机器人和网络控制里 agent 在时刻 $t$ 只能收到 $o_{t-d}$ 和 $r_{t-d}$。
2. **证明 world model 可以把 DPOMDP 化成 latent-space DMDP**：若 learned world model 与原 POMDP congruent，则 $d$ 步延迟 world model 与 $d$ 步延迟 DPOMDP congruent。
3. **提出三种 Dreamer-V3 延迟适配策略**：Extended actor 用 $(m_{t-d}, a_{t-d:t-1})$ 决策；Memoryless actor 只用 $m_{t-d}$；Latent actor 用 world model 从 $m_{t-d}$ 想象到 $\hat{m}_t$。
4. **首次系统展示视觉观测延迟下的 continuous control**：在 DMC vision 上，Extended 相对 naive Agnostic 策略平均最多约 250% 改善，说明显式动作记忆对长延迟更稳。

---

## 读前导览

这篇文章的重点不是提出一个全新的 RL backbone，而是回答一个具体问题：如果观测天然会迟到，[[Dreamer]] 这种 [[Model-Based Reinforcement Learning]] 方法能不能用 latent dynamics 把旧观测补到当前时刻？

阅读路线可以抓住三层：

1. **问题层**：延迟观测让 agent 的输入从当前 $o_t$ 变成历史 $o_{t-d}$，这本质上把控制问题变成局部可观测。
2. **表示层**：Dreamer 的 [[Recurrent State-Space Model]] 把 observation history 压到 latent state $m_t=[h_t,z_t]$，希望这个 latent state 近似 Markov。
3. **策略层**：有了 latent DMDP 后，策略要么显式吃 action buffer，要么用 world model forward dynamics 预测当前 latent。

小结：论文真正有价值的部分是“把延迟处理放在 latent-space world model 里”，而不是只在原始 observation 上做历史拼接。

---

## 问题背景

### 要解决的问题

标准 RL 往往默认动作执行后马上能看到环境反馈。但真实系统里，观测可能因为传感器、通信、计算 offloading 或安全 shield 而延迟。此时 agent 在时刻 $t$ 做动作 $a_t$ 时，只能看到过去的观测 $o_{t-d}$。

这和 action delay 不同：action delay 是动作晚生效，observation delay 是世界已经变了但 agent 还没看到。本文聚焦后者。

### 为什么这比普通 POMDP 更特殊

延迟观测当然可以被看成一种 [[Partially Observable Markov Decision Process|POMDP]]，但它有额外结构：agent 不是任意缺失信息，而是知道自己看到的是 $d$ 步前的信息，并且知道中间自己执行过哪些动作。因此，延迟 MDP 可以扩展成 state：

$$
x_t = (s_{t-d}, a_{t-d}, \ldots, a_{t-1})
$$

在完全可观测 MDP 里，这个 extended state 足够恢复 Markov 性；但视觉输入和部分可观测任务没有真实 $s_t$，所以论文转而使用 world model 的 latent state $m_t$。

---

## 方法详解

### 1. Delayed POMDP

论文把原始 POMDP 写成：

$$
P_o = \langle S, A, T, \Omega, O, \gamma \rangle
$$

其中 $S$ 是状态空间，$A$ 是动作空间，$T(s',r|s,a)$ 是转移和奖励分布，$\Omega$ 是观测空间，$O(o|s)$ 是观测分布，$\gamma$ 是折扣因子。

[[Delayed POMDP]] 定义为：

$$
\langle P_o, D \rangle
$$

其中 $D$ 是观测延迟分布。本文实验中主要使用固定非负整数延迟 $d$，即 agent 在时刻 $t$ 收到 $o_{t-d}$ 和 $r_{t-d}$。

### 2. Delayed MDP 的 extended-state 转换

对 [[Delayed MDP]]，可以把最近观测到的状态和延迟期间执行过的动作拼成 extended state：

$$
\tilde{M} = \langle X, A, \tilde{T}, \gamma \rangle,\quad X=S\times A^d
$$

若

$$
x=(s,a^1,\ldots,a^d),\quad x'=(s',a'^1,\ldots,a'^d)
$$

则扩展转移为：

$$
\tilde{T}(x',r|x,a)=T(s',r|s,a^1)\mathbf{1}\left([a'^1,\ldots,a'^d]=[a^2,\ldots,a^d,a]\right)
$$

含义：环境真实推进用的是 action buffer 中最早的动作 $a^1$；新动作 $a$ 被塞到 buffer 末尾，等待未来生效到 agent 的信息状态里。

### 3. Dreamer world model

论文基于 [[Dreamer]] / Dreamer-V3。其 latent state 包含确定性状态和随机状态：

$$
m_t=[h_t,z_t]
$$

[[Recurrent State-Space Model|RSSM]] 更新为：

$$
h_t=f_\phi(h_{t-1},z_{t-1},a_{t-1})
$$

$$
z_t\sim q_\phi(z_t|o_t,h_t)
$$

想象 rollout 时不再读真实观测，而使用 prior：

$$
z'_t\sim p_\phi(z'_t|h_t)
$$

关键直觉：如果 world model 学得足够好，$m_t$ 就是对历史观测的近似 Markov 压缩。于是原始 DPOMDP 可以转化成 latent-space DMDP。

### 4. World model congruence

论文定义：若对任意动作序列 $\vec{a}=\{a_t\}_{t\ge0}$，在真实 POMDP 中 rollout 并喂给 world model interaction mode 得到的 $\{m_t,r_t\}$，与 world model imagination mode 直接 rollout 得到的 $\{m_t,r_t\}$ 分布一致，则称 world model $\hat{M}$ 与 POMDP $P_o$ congruent。

核心命题可以概括为：

$$
\hat{M}\cong P_o \Rightarrow \hat{M}^d\cong P_o^d
$$

也就是说，如果无延迟 world model 能模拟原环境，那么按延迟方式读取 latent state 和 reward 后，它也能模拟延迟环境。这个命题支撑了后面的训练策略：world model 仍可用对齐后的无延迟数据训练，actor-critic 部分再显式处理延迟。

### 5. Delay-aware training

world model 学习仍使用 replay buffer 中对齐后的 undelayed transition：

$$
\{(o_t,a_t,r_t)\}_{t\ge0}
$$

但 actor 做决策时必须承认当前只能拿到 $t-d$ 的信息。因此论文把改动集中在 actor 输入上。

### 6. Extended actor

Extended actor 显式使用 latent extended state：

$$
x_t=(m_{t-d},a_{t-d},\ldots,a_{t-1})
$$

策略写成：

$$
a_t\sim \pi_\theta(a_t|x_t)
$$

critic 在训练时可以等待真实 latent 变得可见，所以仍估计：

$$
V_\psi(m_t)
$$

这一路径最接近 DMDP 的理论转换。代价是策略网络必须处理随 delay 增长的 action buffer，输入维度和 credit assignment 都更难。

### 7. Memoryless actor

Memoryless actor 是 Extended actor 的简化版：

$$
a_t\sim \pi_\theta(a_t|m_{t-d})
$$

它不显式保存 action memory。论文的解释是，在没有新观测进入的窗口里，policy network 理论上可以把后续动作隐含编码在自身计算中。实验显示它在短延迟上有竞争力，但长延迟下不如 Extended 稳。

### 8. Latent actor

Latent actor 保持原 Dreamer policy 架构不变，先用 world model 从 $m_{t-d}$ rollout 到当前 latent：

$$
\hat{m}_t = \operatorname{Imagine}_{\hat{M}}(m_{t-d},a_{t-d:t-1})
$$

再决策：

$$
a_t\sim \pi_\theta(a_t|\hat{m}_t)
$$

这在短延迟下很自然，但长延迟会累积 one-step prediction error，导致 $\hat{m}_t$ 偏离真实 latent。

### 9. Agnostic baseline

Agnostic 是一个 naive world model baseline：训练时完全不感知延迟，测试时遇到延迟再用 latent imagination 补当前状态。它不需要知道训练期 delay distribution，因此部署方便；但随着 delay 增大，训练和测试分布差距变大，性能下降更快。

---

## 关键图表

### Figure 1: Dreamer 与两种延迟适配方式

![[assets/RLDelayedObservations/RLDelayedObservations_fig1_dreamer_delay_strategies.png]]

**说明**：上半部分是标准 Dreamer 的 world-model learning 和 actor-critic learning；下半部分展示 Extended actor 与 Latent state imagination。Extended 直接把延迟 latent 和 action buffer 输入 actor，Latent 则先在 latent space 中想象当前状态。

### Figure 2: 延迟控制的困难性示例

![[assets/RLDelayedObservations/RLDelayedObservations_fig2_hardness_example.png]]

**说明**：该三状态 MDP 表明，即使只加入一步 observation delay，最优价值也可能相对无延迟情况显著下降。核心比值为：

$$
\frac{\tilde{V}^{*}(s_1)}{V^{*}(s_1)}
=
\frac{1-\gamma}{(1-\gamma\delta)(1-\gamma(1-\delta))}
$$

当 $\delta=0$ 时比值为 1；当 $\delta=\frac{1}{2}$ 且 $\gamma\to1$ 时，比值趋近 0。

### Figure 3: 不同延迟下的归一化回报

![[assets/RLDelayedObservations/RLDelayedObservations_fig3_normalized_returns.png]]

**说明**：Gym、DMC proprio、DMC vision 上，Extended 在较长延迟时整体更稳。Agnostic 和 Latent 在短延迟上可用，但随着 delay 增长，latent imagination 的误差累积会更明显。论文报告 Extended 在 DMC vision 中相对 Agnostic 平均提升最高约 250%。

### Figure 4: 可观测性降低时的鲁棒性

![[assets/RLDelayedObservations/RLDelayedObservations_fig4_observability.png]]

**说明**：在 HalfCheetah-v4、$d=5$ 下，作者移除比例为 $\rho$ 的速度分量来模拟更强部分可观测性。Extended 和 D-TRPO 能从历史中恢复速度线索；DC-AC 随可观测性下降显著退化。

### Table 1: Gym 最终测试回报

![[assets/RLDelayedObservations/RLDelayedObservations_table1_gym_returns.png]]

**说明**：Gym 任务包括 HalfCheetah-v4、HumanoidStandup-v4、Reacher-v4、Swimmer-v4。Dreamer 变体总体显著优于 D-TRPO；DC-AC 在 Reacher-v4 和部分任务上仍很强，说明 Dreamer backbone 本身的任务适配会影响最终结论。

### Table 2: DMC proprio 最终测试回报

![[assets/RLDelayedObservations/RLDelayedObservations_table2_dmc_proprio_returns.png]]

**说明**：DMC proprio 任务中，短延迟下 Memoryless / Latent / Agnostic 经常接近 Extended；长延迟下 Extended 更稳，尤其在 Cheetah Run、Walker Walk 这类需要持续动力学预测的任务中更明显。

### Table 3: DMC vision 最终测试回报

![[assets/RLDelayedObservations/RLDelayedObservations_table3_dmc_vision_returns.png]]

**说明**：视觉输入天然更接近 POMDP，延迟进一步放大 partial observability。Extended 在 Cartpole、Cheetah、Hopper、Walker 的长延迟条件下优势清楚，但 Acrobot / Finger Spin 等任务仍显示出方法间差异和任务敏感性。

### Figure 5: Gym 训练曲线

![[assets/RLDelayedObservations/RLDelayedObservations_fig5_gym_training_curves.png]]

**说明**：Dreamer 变体只用 500K 环境交互；D-TRPO 和 DC-AC 分别使用 5M 和 1M 交互。训练曲线说明比较时要同时看 sample budget 和最终性能。

### Figure 6: DMC proprio 训练曲线

![[assets/RLDelayedObservations/RLDelayedObservations_fig6_dmc_proprio_training_curves.png]]

**说明**：DMC proprio 中短延迟不总是 Extended 最优，但 delay 增大后不带 action memory 或长期 latent rollout 的方法更容易掉队。

### Figure 7: DMC vision 训练曲线

![[assets/RLDelayedObservations/RLDelayedObservations_fig7_dmc_vision_training_curves.png]]

**说明**：DMC vision 使用 1M 环境交互。视觉观测下，latent dynamics 的表示能力决定了方法是否能把历史帧和 action buffer 转化为有效的当前 belief。

---

## 实验设置

### 任务

| 类型 | 任务 |
| --- | --- |
| Gym / MuJoCo | HalfCheetah-v4, HumanoidStandup-v4, Reacher-v4, Swimmer-v4 |
| DMC proprio | Acrobot Swingup, Cartpole Balance, Cheetah Run, Finger Spin, Hopper Hop, Walker Walk |
| DMC vision | 同上，但输入为视觉观测 |

### 方法对比

| 方法         | 训练/测试特点                                         |
| ---------- | ----------------------------------------------- |
| Extended   | delay-aware 训练；actor 输入 $(m_{t-d},a_{t-d:t-1})$ |
| Memoryless | delay-aware 训练；actor 只输入 $m_{t-d}$              |
| Latent     | delay-aware 训练；用 world model 想象 $\hat{m}_t$     |
| Agnostic   | 无延迟训练；测试时才做 latent imagination                  |
| D-TRPO     | 先前 delayed RL baseline，Gym 上训练 5M steps         |
| DC-AC      | 先前 delayed RL baseline，Gym 上训练 1M steps         |

### 关键结论

1. Extended 在长延迟和视觉观测下最稳，因为它避免了 Latent / Agnostic 的多步 one-step prediction error 累积。
2. Memoryless 在短延迟下常常足够好，说明并非所有任务都需要显式 action buffer。
3. Agnostic 部署简单，但训练时不见 delay，delay 越长 distribution shift 越严重。
4. D-TRPO / DC-AC 在部分 Gym 任务仍有竞争力，论文结果不是简单碾压，而是说明 world model 尤其适合更部分可观测、视觉化的 delayed control。

---

## 批判性思考

### 优点

1. **问题建模清楚**：把 observation delay 放进 POMDP，而不是只沿用 fully-observable delayed MDP 假设。
2. **理论连接简洁**：Proposition 3 把 world model congruence 和 delay transformation 连接起来，为 latent-space DMDP 提供了合理依据。
3. **实验覆盖视觉输入**：这点比许多 delayed RL 工作更接近真实机器人场景，因为真实传感器大多不是低维 state vector。

### 局限

1. **强依赖 world model 质量**：如果 RSSM latent 没学好，后面的 Extended / Latent 都会在错误状态空间里补偿延迟。
2. **固定延迟为主**：论文说方法可扩展到随机延迟，但主要实验是固定 $d$，对真实异步 sensor latency 的覆盖还不够。
3. **Extended 的输入随 delay 增长**：action buffer 越长，策略网络越难训练，长延迟下可能需要 Transformer/RNN 而不是简单 MLP。
4. **超参数敏感性仍存在**：作者自己也指出 imagination horizon 在延迟 setting 下可能需要重新调；沿用 Dreamer 默认设置并不总是最优。

### 我会如何继续做

1. 用随机延迟、丢帧和 sensor-specific latency 测试 Extended 是否仍稳定。
2. 把 action buffer 编码器换成轻量 Transformer 或 state-space model，避免手工拼接导致维度膨胀。
3. 加入 uncertainty-aware policy，让 actor 不只看 $\hat{m}_t$，还看 latent rollout 的不确定性。
4. 在真实机器人视觉控制中比较 Extended 与简单 frame-stack/RNN baseline，确认 world model 的额外成本是否值得。

---

## 关联笔记

### 基于

- [[Dreamer]]：本文的实验 backbone。
- [[World Model]]：将高维观测压缩为 latent dynamics。
- [[Recurrent State-Space Model]]：Dreamer world model 的核心 latent dynamics。
- [[Partially Observable Markov Decision Process]]：延迟观测被建模为结构化 POMDP。

### 对比

- [[Observation Delay]]：本文处理的核心延迟类型。
- [[Communication Delay]]：不是本文重点，但和分布式机器人/多智能体系统密切相关。
- [[Information Delay]]：RBC 讨论的更复杂复合延迟；可以视作 observation delay 与 communication delay 的叠加。

### 方法相关

- [[Delayed POMDP]]
- [[Delayed MDP]]
- [[Model-Based Reinforcement Learning]]

---

## 速查卡片

> [!summary] Reinforcement Learning from Delayed Observations via World Models
> - **核心**：用 world model latent state 把 delayed POMDP 转为 latent delayed MDP。
> - **方法**：Extended actor 显式输入 delayed latent + action buffer；Latent actor 用 RSSM rollout 预测当前 latent。
> - **结果**：Extended 在长延迟和视觉 DMC 上最稳，相对 Agnostic 在 DMC vision 中平均最高约 250% 改善。
> - **风险**：高度依赖 world model 质量；固定延迟实验多，真实随机延迟验证不足。

---

*笔记创建时间: 2026-06-22*
