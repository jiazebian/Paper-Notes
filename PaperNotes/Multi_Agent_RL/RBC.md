---
title: "RBC: Retroactive Belief State Compensation for Multi-Agent Collaboration Under Information Delay"
method_name: RBC
authors:
  - Anonymous Author(s)
year: 2026
venue: AAMAS 2026
tags:
  - multi-agent-reinforcement-learning
  - information-delay
  - communication-delay
  - belief-state
  - intent-inference
  - smac
zotero_collection: _inbox
image_source: local
created: 2026-05-25
pdf: "[[PaperNotes/papers/Multi_Agent_RL/RBC__Huo_DongKun_.pdf|PDF]]"
---

# 论文笔记：RBC

## 元信息

| 项目     | 内容                                                                                                    |
| ------ | ----------------------------------------------------------------------------------------------------- |
| 标题     | RBC: Retroactive Belief State Compensation for Multi-Agent Collaboration Under Information Delay      |
| 作者     | Anonymous Author(s)，Submission Id 130；本地文件名包含 Huo DongKun，但 PDF 正文为匿名稿                                |
| 会议     | AAMAS 2026，Paphos, Cyprus, May 25-29, 2026                                                            |
| 主题     | [[Multi-Agent Reinforcement Learning]]、[[Information Delay]]、[[Belief State]]、[[Communication Delay]] |
| 本地 PDF | [[PaperNotes/papers/Multi_Agent_RL/RBC__Huo_DongKun_.pdf]]                                                      |
| 对比基线   | [[QMIX]]、NDQ、MASIA、MAIC、CACOM、T2MAC                                                                   |
| 实验平台   | [[SMAC]]、[[SMACv2]]                                                                                   |

---

## 一句话总结

> RBC 用“延迟信息到达后回滚重建信念状态 + 推断队友短期意图”的方式，让多智能体在观察延迟、通信延迟及二者叠加时仍能协同决策。

---

## 核心贡献

1. **提出 [[Information Delay]] 问题定义**：不只看单独的 [[Observation Delay]] 或 [[Communication Delay]]，而是强调二者叠加时，消息本身可能已经由过期观测生成，导致源头级陈旧性被继续传播。
2. **提出 [[Retroactive Belief State Compensation|RBC]] 框架**：每个 agent 用 [[Recurrent State-Space Model]] / [[Variational Autoencoder]] 风格的潜变量信念状态表示当前认知，并在延迟信息最终到达时，从信息生成时刻回滚并重新 rollout 潜在轨迹。
3. **加入 [[Intent Inference]] 通信机制**：消息不只是观测特征，而是短期行动计划的潜变量；agent 通过注意力聚合队友 intent，得到更同步的联合行为。
4. **系统评估三类延迟**：在 [[SMAC]] 与 [[SMACv2]] 上分别测试无延迟、通信延迟、观察延迟、信息延迟，RBC 在延迟场景中整体优于通信类 MARL baseline。

---

## 问题背景

### 这篇文章真正想解决什么

[[Multi-Agent Reinforcement Learning]] 中，每个 agent 只有局部观测，需要依赖通信或历史记忆构造 [[Belief State]]。理想情况下，agent 在时刻 $t$ 的 belief 应该足够接近当前真实环境状态；但现实系统中传感器、网络和通信链路都可能有延迟。延迟会让 agent 的输入不是 $o_{i,t}$ 和当前队友消息，而是 $\tilde{o}_{i,t}$ 与 $\tilde{m}_{\cdot i,t}$。

文章的关键判断是：**通信延迟和观察延迟不能简单分开处理**。如果队友发来的消息本身是基于过期观察生成的，那么即使通信模块做了 delay compensation，它补偿的也可能是“已经污染过的 belief”。这就是作者称为 [[Information Delay]] 的复合延迟问题。

### 先理解：多智能体强化学习为什么需要通信

在单智能体强化学习里，决策者通常只需要根据自己的观测和历史来估计环境状态；而在多智能体合作任务里，一个 agent 的最优动作常常取决于**其他 agent 正在看什么、准备做什么、以及它们是否已经改变计划**。例如在 [[SMAC]] 中，一个单位是否应该集火、后撤、卡位或支援，不仅取决于自己附近的敌人，也取决于队友是否已经锁定同一目标、是否血量危险、是否正在移动到支援位置。

通信的作用就是把局部视角拼成更接近全局的协作视角。每个 agent 可以把自己的观测、隐藏状态或意图压缩成 message 发给队友，让队友的策略不只依赖本地观测 $o_{i,t}$，还依赖来自其他 agent 的信息 $m_{j \to i,t}$。因此，通信在 MARL 中不是“额外信息通道”这么简单，而是用来维持联合策略一致性的机制：大家要在同一个时间尺度上理解战场、分工和下一步行动。

### 通信延迟到底破坏了什么

通信延迟指的是：队友在时刻 $t-d$ 生成的消息，直到时刻 $t$ 才被当前 agent 收到。表面上看，这只是“消息晚到了 $d$ 步”；真正的问题是，合作决策对时间非常敏感，晚到的消息描述的是**过去的队友状态和过去的环境局面**。

可以把它理解成三层错位：

1. **状态错位**：消息里的敌我位置、血量、可攻击目标，可能已经不是当前真实状态。
2. **意图错位**：队友当时准备做的动作，可能已经因为新观测或环境变化而改变。
3. **协作错位**：当前 agent 如果按旧消息行动，可能会集火已经死亡的目标、支援已经脱离危险的队友，或者和队友同时补位到错误位置。

所以，通信延迟不是简单的“少了一点信息”，而是让 agent 拿到了**看似有信息、但时间戳已经过期的信息**。这比完全没有通信更危险，因为策略网络可能仍然会把这条 stale message 当成可靠输入。

### 为什么观察延迟和通信延迟叠加后更麻烦

观察延迟是本地传感器或环境反馈慢了：agent 在时刻 $t$ 看到的可能是 $t-d^{obs}$ 的观测。通信延迟是队友消息传输慢了：agent 在时刻 $t$ 收到的可能是队友在 $t-d^{com}$ 发出的消息。RBC 关心的 [[Information Delay]] 难点在于，这两者会串联起来。

关键不只是“消息传得慢”，而是“消息生成时就可能已经基于过期观测”。也就是说，队友 $j$ 在生成 $m_{j \to i}$ 时，它自己的输入可能已经是 $\tilde{o}_{j,t}$；这条消息再经过通信延迟到达 agent $i$ 时，就变成了双重陈旧的信息。形式上可以粗略理解为：

$$
\text{stale message} =
\text{delayed communication}(\text{message generated from delayed observation})
$$

这会造成一个很隐蔽的问题：如果只补偿通信延迟，模型可能只是把一条“由旧观测生成的旧消息”往当前时刻对齐；如果只补偿观察延迟，又无法处理队友消息在网络中继续变旧。RBC 因此强调，真正需要补偿的是 agent 的 [[Belief State]] 轨迹，而不只是某一条观测或某一条消息。

### 为什么这个问题难

1. [[Partially Observable Markov Decision Process|局部可观测性]] 已经让 agent 需要靠历史与通信近似全局状态；延迟会进一步破坏这个近似。
2. 延迟是异步、随机、agent 间不一致的。相同局部输入和相同行动在不同隐含延迟下可能对应不同真实状态转移，训练信号会变得非平稳。
3. 单独处理观察延迟的方法通常默认通信是即时的；单独处理通信延迟的方法又常忽略消息源头的 observation staleness。
4. 对合作任务来说，延迟不只影响单个 agent 的感知，还会造成 target selection、formation control、support action 的集体不一致。

### 本文动机

作者的核心思路是：既然延迟信息迟早会到达，那么不能只在当前时刻用预测值硬顶过去；还应该在真实信息到达后，回到它的生成时刻，修正之后的潜在 belief 轨迹。也就是说，RBC 不把补偿看成一次性预测，而是看成一个持续的“回滚-重建-再决策”过程。

### 论文 Background 部分的正式定义

论文把带延迟的多智能体决策过程写成 [[DDec-POMDP|Delayed Decentralized Partially Observable Markov Decision Process]]：

$$
\langle\mathcal{N},\mathcal{S},\mathcal{A},\mathcal{P},\Omega,\mathcal{O},\mathcal{R},\gamma,\mathcal{M},\mathcal{D}\rangle
$$

这里新增的关键对象是 $\mathcal{M}$ 和 $\mathcal{D}$：$\mathcal{M}$ 表示 agent 之间传递的消息空间，$\mathcal{D}$ 表示联合延迟空间，包含 observation delay $d^{obs}$ 与 communication delay $d^{com}$。论文中特别强调二者都是随机整数变量：$d^{obs}$ 是环境状态 $s_t$ 发生到 agent 收到对应观测 $o_{i,t}$ 之间的时间差，$d^{com}$ 是消息从发送到接收之间的时间差。

在无延迟条件下，agent $i$ 的 belief 可以写成：

$$
b_{i,t}(s_t)=P(s_t\mid\tau_{i,t})
$$

其中 $\tau_{i,t}$ 是由本地观测和动作构成的理想历史轨迹。加入 information delay 后，agent 实际只能看到延迟观测 $\tilde{o}_{i,t}=o_{i,t-d^{obs}}$ 和延迟队友消息 $\tilde{m}_{\cdot i,t}$，于是只能构造：

$$
\tilde{b}_{i,t}(s_t)=P(s_t\mid\tilde{\tau}_{i,t})
$$

这个 $\tilde{\tau}_{i,t}$ 才是论文真正要处理的对象：它不是简单少了几帧信息，而是整条历史都被 delayed observation 和 delayed communication 污染过。因此，RBC 的目标不是直接恢复某个单步观测，而是利用历史信息重建一个更接近理想轨迹 $\tau_{i,t}$ 的估计轨迹 $\hat{\tau}_{i,t}$，从而让当前 belief 尽量重新对齐真实状态。

---

## 方法详解

### 整体架构

RBC 的执行链路可以理解为：

1. agent 接收本地观测和队友消息，形成输入 $x_{i,t}$。
2. [[Variational Autoencoder|变分编码器]] 将输入编码成随机潜变量 $z_{i,t}$，[[Gated Recurrent Unit|GRU]] 维护确定性隐藏状态 $h_{i,t}$。
3. 二者组合成基础 [[Belief State]] $b_{i,t}=(h_{i,t},z_{i,t})$。
4. 若当前输入延迟，[[Retroactive Cell]] 根据历史状态预测替代潜变量 $\hat{z}_{i,t}$。
5. 若过期信息在之后到达，[[Retroactive Reconstruction]] 从 $t-d$ 时刻回滚，并用已到达信息和 projector 重新生成 $t$ 前的潜在轨迹。
6. [[Intent Inference]] 从 belief 和动作中学习短期意图，通信时交换 intent；接收方用 [[Attention Mechanism]] 聚合队友 intent。
7. 最终将 $h_{i,t}$、$z_{i,t}$、$e^{final}_{i,t}$ 拼接后输入局部 Q 网络，再经 mixing network 得到 $Q_{tot}$。

![[PaperNotes/papers/Multi_Agent_RL/RBC_figures/RBC_fig2_architecture.png]]

**Figure 2 解读**：右侧是 Retroactive Cell 和 Variational Encoder；中间是 agent 内部的延迟补偿、消息交换与多步重建；左侧是 intent inference 与 message aggregation；顶部是 CTDE 风格的 mixing network。整图说明 RBC 并不是只加一个通信模块，而是在感知 latent、队友 intent、全局 value decomposition 三个层面同时接入。

### 模块 1：Variational Encoder

Variational Encoder 的目标是从输入 $x_{i,t}$ 中提炼 compact latent。输入包含 agent 自身观察和从队友收到的消息：

$$
x_{i,t}=\{o_{i,t},m_{ji,t}\mid j\ne i,j\in\mathcal{N}\}
$$

它借鉴 [[Recurrent State-Space Model]]：用确定性隐藏状态 $h_{i,t}$ 记录历史动力学，用随机潜变量 $z_{i,t}$ 表示当前不确定信息。这样的好处是把高维、噪声、局部观测转成更适合 rollout 和重建的状态空间。

### 模块 2：Retroactive Cell

Retroactive Cell 处理“当前输入还没到”的情况。它训练一个 latent projector，仅根据历史隐藏状态预测当前潜变量分布：

$$
q^{proj}_{\phi}(z_{i,t}\mid h_{i,t})
$$

当真实输入 $x_{i,t}$ 延迟时，agent 先从该 projector 采样 $\hat{z}_{i,t}$，与 $h_{i,t}$ 构成临时 belief：

$$
\hat{b}_{i,t}=(h_{i,t},\hat{z}_{i,t})
$$

这个模块本质上是在 learned latent dynamics 中做短期预测。它不是最终答案，而是为了让 agent 在信息未到时仍能行动。

### 模块 3：Retroactive Reconstruction

这是 RBC 最有辨识度的部分。当延迟信息 $\tilde{x}_{i,t}=\{x_{i,t-d_x}\}_{d_x\in\mathcal{D}}$ 到达时，系统取 $d=\max(d_x)$，回到 $t-d$ 的历史 belief，丢弃之后由猜测产生的 biased trajectory，然后用记录下来的动作 $a_{i,t-d:t-1}$ 和 Retroactive Cell 重新 rollout。

这个设计在语义上很重要：它承认过去几步的 belief 可能错了，不是简单把新消息拼到当前输入里，而是重新计算这几步的 latent trajectory。因此它能减少预测误差在时间上的累积。

### 模块 4：Intent Generation 与 Intent Inference

RBC 认为协作不只需要知道队友“看到了什么”，还要知道队友“准备做什么”。因此每个 agent 生成一个低维 intent $e_{i,t}$。文章设计了两个分布：

- Intent Encoder $p_{\varphi}(e_{i,t}\mid b_{i,t})$：从当前 belief 生成 intent。
- Intent Inference $q_{\epsilon}(e_{i,t}\mid b_{i,t},a_{i,t})$：利用实际动作反推更准确的 intent。

作者用变分互信息下界的思想，让生成的 intent 与未来动作相关。这个机制类似把通信内容从 raw observation feature 提升为 short-term action plan。

### 模块 5：Message Aggregation

接收队友 intent 后，agent 以自己的 intent 为 query，以队友 intent 为 key/value 做 attention aggregation。得到的 $e^{aggr}_{i,t}$ 再通过 residual 加到本地 intent 上，形成 $e^{final}_{i,t}$。最后的决策 belief 是：

$$
b_{i,t}=\operatorname{concat}(h_{i,t},z_{i,t},e^{final}_{i,t})
$$

这个结构让 policy 同时看到三类信息：自身历史动力学、当前 latent state、队友当前意图估计。

---

## 关键公式

### 公式 1：[[DDec-POMDP|延迟去中心化 POMDP]]

$$
\langle\mathcal{N},\mathcal{S},\mathcal{A},\mathcal{P},\Omega,\mathcal{O},\mathcal{R},\gamma,\mathcal{M},\mathcal{D}\rangle
$$

**含义**：作者把带观察延迟和通信延迟的多智能体决策过程建模为 DDec-POMDP。$\mathcal{D}$ 同时包含观察延迟 $d^{obs}$ 和通信延迟 $d^{com}$。

**符号说明**：
- $\mathcal{N}$：agent 集合。
- $\mathcal{S}$：全局状态空间。
- $\mathcal{A}$：联合动作空间。
- $\Omega$、$\mathcal{O}$：观测函数与观测空间。
- $\mathcal{M}$：消息空间。
- $\mathcal{D}$：联合延迟空间。

### 公式 2：[[Belief State|理想与延迟 belief]]

$$
b_{i,t}(s_t)=P(s_t\mid\tau_{i,t}),\quad
\tilde{b}_{i,t}(s_t)=P(s_t\mid\tilde{\tau}_{i,t})
$$

**含义**：理想 belief 由即时轨迹 $\tau_{i,t}$ 构造；延迟场景中，agent 只能基于被延迟污染的 $\tilde{\tau}_{i,t}$ 构造 belief。

**符号说明**：
- $\tau_{i,t}=(o_{i,0},a_{i,0},\ldots,o_{i,t})$：理想局部轨迹。
- $\tilde{\tau}_{i,t}=(\tilde{o}_{i,0},\tilde{m}_{\cdot i,0},a_{i,0},\ldots,\tilde{o}_{i,t},\tilde{m}_{\cdot i,t})$：延迟污染后的轨迹。
- $\tilde{m}_{\cdot i,t}$：从队友收到的延迟消息集合。

### 公式 3：[[Gated Recurrent Unit|确定性隐藏状态更新]]

$$
h_{i,t}=f_{GRU}(h_{i,t-1},z_{i,t-1},a_{i,t-1})
$$

**含义**：GRU 根据上一时刻隐藏状态、上一时刻 stochastic latent 和上一动作更新 deterministic latent state。

**符号说明**：
- $h_{i,t}$：确定性历史表示。
- $z_{i,t-1}$：上一时刻随机潜变量。
- $a_{i,t-1}$：上一动作。

### 公式 4：[[Variational Autoencoder|后验潜变量采样]]

$$
z_{i,t}\sim q_{\phi}(z_{i,t}\mid h_{i,t},x_{i,t})
$$

**含义**：当当前输入可用时，从 posterior encoder 中采样当前随机潜变量。

**符号说明**：
- $q_{\phi}$：变分编码器。
- $x_{i,t}$：当前观测和收到消息的集合。
- $z_{i,t}$：当前 stochastic latent。

### 公式 5：[[Reconstruction Loss|输入重建损失]]

$$
\mathcal{L}_{recon}=\mathbb{E}_{q_{\phi}(z_{i,t}\mid h_{i,t},x_{i,t})}
\left[-\log p_{\theta}(x_{i,t}\mid h_{i,t},z_{i,t})\right]
$$

**含义**：强制 latent $z_{i,t}$ 保留足够信息，使 decoder 能重建当前输入。

**符号说明**：
- $p_{\theta}$：decoder。
- $\mathcal{L}_{recon}$：负对数似然形式的重建损失。

### 公式 6：[[KL Divergence|latent projector KL 损失]]

$$
\mathcal{L}_{proj}=\mathbb{E}\left[
D_{KL}\left(q_{\phi}(z_{i,t}\mid h_{i,t},x_{i,t})\|q^{proj}_{\phi}(z_{i,t}\mid h_{i,t})\right)
\right]
$$

**含义**：让只看历史的 projector 尽量接近看见真实输入后的 posterior，方便在输入延迟时预测 latent。

**符号说明**：
- $q^{proj}_{\phi}$：history-only latent projector。
- $D_{KL}$：KL 散度。

### 公式 7：[[Retroactive Reconstruction|回滚重建递推]]

$$
h'_{i,k+1}=f_{GRU}(h'_{i,k},z'_{i,k},a_{i,k})
$$

$$
z'_{i,k+1}\sim
\begin{cases}
q_{\phi}(z\mid h'_{i,k+1},x_{i,k+1}), & x_{i,k+1}\ \text{has arrived} \\
q^{proj}_{\phi}(z\mid h'_{i,k+1}), & x_{i,k+1}\ \text{has delayed}
\end{cases}
$$

**含义**：从收到延迟信息对应的历史时刻开始，逐步重新计算后续 latent trajectory；已到达的信息用 posterior，仍未到达的信息用 projector。

**符号说明**：
- $k=t-d,\ldots,t-1$：重建区间。
- $h'、z'$：重建后的 latent states。
- $d$：当前涉及延迟中的最大延迟。

### 公式 8：[[Intent Inference|意图损失]]

$$
\mathcal{L}_{intent}=\mathbb{E}\left[
D_{KL}\left(q_{\epsilon}(e_{i,t}\mid b_{i,t},a_{i,t})\|p_{\varphi}(e_{i,t}\mid b_{i,t})\right)
\right]
$$

**含义**：让由 belief 生成的 intent 接近由 belief 和实际动作反推的 intent，从而提高 intent 与行动之间的互信息。

**符号说明**：
- $p_{\varphi}$：intent encoder。
- $q_{\epsilon}$：intent inference module。
- $e_{i,t}$：agent 的短期意图表示。

### 公式 9：[[Attention Mechanism|意图注意力聚合]]

$$
\alpha_{ij}=\operatorname{softmax}_j\left(
\frac{(W^Qe_{i,t})^T(W^Ke'_{j,t})}{\sqrt{d_k}}
\right)
$$

$$
e^{aggr}_{i,t}=\sum_{j\ne i}\alpha_{ij}(W^Ve'_{j,t})
$$

**含义**：agent $i$ 用本地 intent 查询队友 intent，选择更相关的队友意图并聚合。

**符号说明**：
- $e'_{j,t}$：从队友 $j$ 收到或重建出的 intent。
- $W^Q,W^K,W^V$：query/key/value 线性变换矩阵。
- $d_k$：key 维度。

### 公式 10：[[CTDE|TD 损失与总目标]]

$$
\mathcal{L}_{TD}=\mathbb{E}_{(\tau,a,r,\tau')\sim\mathcal{B}}\left[(y-Q_{tot}(\tau,a))^2\right]
$$

$$
y=r+\gamma\max_{a'}Q_{tot}(\tau',a')
$$

$$
\mathcal{L}_{total}=\mathcal{L}_{TD}+\lambda_o\mathcal{L}_{recon}+\lambda_p\mathcal{L}_{proj}+\lambda_e\mathcal{L}_{intent}
$$

**含义**：RBC 仍是 centralized training decentralized execution 的 value factorization 框架；额外的 recon/projector/intent loss 作为辅助训练信号。

**符号说明**：
- $Q_{tot}$：mixing network 输出的全局动作价值。
- $\mathcal{B}$：replay buffer。
- $\lambda_o,\lambda_p,\lambda_e$：辅助损失权重。

---

## 关键图表

### Figure 1：复合延迟比单独延迟破坏更大

![[PaperNotes/papers/Multi_Agent_RL/RBC_figures/RBC_fig1_delay_types.png]]

**说明**：在 SMAC 多个任务上，information delay 的 win rate 通常低于单独 communication delay 或 observation delay。它是全文问题定义的动机图：复合延迟不是两个独立小问题的简单相加，而会造成更强的性能坍塌。

### Figure 2：RBC 网络结构

![[PaperNotes/papers/Multi_Agent_RL/RBC_figures/RBC_fig2_architecture.png]]

**说明**：图中包含 Variational Encoder、Retroactive Cell、Multi-Step Reconstruction、Intent Encoder、Intent Inference、Message Aggregation 和 Mixing Network。重点看右侧 Retroactive Cell：它同时承担从历史预测 latent 和在延迟信息到达后重建 latent trajectory 的功能。

### Figure 3：无延迟环境下 RBC 不是靠牺牲正常性能换鲁棒性

![[PaperNotes/papers/Multi_Agent_RL/RBC_figures/RBC_fig3_delay_free_curves.png]]

**说明**：在 delay-free SMAC / SMACv2 中，RBC 与强 baseline 表现相当或更优。MMM2、5m_vs_6m 上收敛速度和最终 win rate 都在第一梯队；SMACv2 三个种族场景中，各方法接近，但 RBC 保持较低方差和较早脱离随机策略阶段。这个图说明 RBC 的 auxiliary modules 没有明显拖累无延迟性能。

### Table 1：强延迟设定下的主结果

![[PaperNotes/papers/Multi_Agent_RL/RBC_figures/RBC_table1_delay_results.png]]

**说明**：Table 1 展示 No Delay、Communication Delay、Observation Delay、Level B Information Delay 下，RBC 在多数列获得最优或接近最优结果。最值得关注的是信息延迟 Level B：RBC 在 MMM2 上达到 $62.21\pm7.3$，远高于 MAIC 的 $28.09\pm5.2$、CACOM 的 $17.08\pm4.0$；在 corridor 上达到 $28.71\pm4.7$，也明显高于其他方法。

### Figure 4：消融实验

![[PaperNotes/papers/Multi_Agent_RL/RBC_figures/RBC_fig4_ablation.png]]

**说明**：消融项包括 w/o L、w/o E、w/o B，其中 L 是 variational encoder loss，E 是 intent generation/inference loss，B 是二者都去掉。延迟场景下去掉 intent 相关损失下降最明显，说明 intent 是抗异步协作退化的关键模块；去掉 latent loss 也会降低性能，说明 RSSM/VAE 式 belief representation 对延迟补偿有实际贡献。

### Table 2：较轻延迟 Level A / mild delay 附录结果

![[PaperNotes/papers/Multi_Agent_RL/RBC_figures/RBC_table2_mild_delay_results.png]]

**说明**：Table 2 是附录中的 mild delay 结果：communication delay 使用 $\mathcal{N}(3,2)$，observation delay 使用 $\mathcal{N}(1,1)$，Level A information delay 同时包含二者。RBC 在 Level A information delay 下仍在 5m_vs_6m、MMM2、corridor、protoss、terran、zerg 六列中全部标星或第一梯队，说明方法不只对强延迟有效，在较轻异步条件下也稳定。

---

## 实验设计

### Benchmark

| 数据集 / 环境 | 特点 | 本文用途 |
|--------------|------|----------|
| [[SMAC]] | StarCraft II 多智能体微操，局部可观测、强协作 | 标准 MARL 协同基准 |
| [[SMACv2]] | 相比 SMAC 更强调异构单位和动态性 | 测试更强不确定性和泛化鲁棒性 |

### Baselines

| 方法 | 类型 | 作用 |
|------|------|------|
| [[QMIX]] | value factorization，无显式通信 | 基础 CTDE baseline |
| NDQ | 通信压缩 / 信息最小冗余 | 高效通信 baseline |
| MASIA | 自监督信息聚合 | 大规模空间任务中的通信聚合 baseline |
| MAIC | incentive communication | 通过消息影响队友 Q 值 |
| CACOM | context-aware communication | 上下文感知个性化消息 |
| T2MAC | targeted/trusted communication | 选择性参与和证据驱动整合 |

### 延迟设定

| 类型 | 说明 |
|------|------|
| No Delay | 正常训练和评估，无观察/通信延迟 |
| Communication Delay | 消息传输延迟，测试 $\mathcal{N}(3,2)$ 与 $\mathcal{N}(5,2)$ |
| Observation Delay | 本地观测延迟，测试 $\mathcal{N}(1,1)$ 与 $\mathcal{N}(2,1)$ |
| Information Delay | 观察延迟与通信延迟叠加；Level A 为 $d^{obs}\sim\mathcal{N}(1,1)$、$d^{com}\sim\mathcal{N}(3,2)$，Level B 为 $d^{obs}\sim\mathcal{N}(1,1)$、$d^{com}\sim\mathcal{N}(5,2)$ |

### 关键实验结论

1. **无延迟下 RBC 保持竞争力**：不是只为延迟场景特化，在正常环境中仍能达到或接近 best baseline。
2. **通信延迟下优势来自队友 belief 和 intent 的补偿**：RBC 不直接相信 stale message，而是用 latent reconstruction 和 intent aggregation 推断队友当前计划；但在个别任务上仍可能被专门通信方法追平或略超，例如 Table 1 的 communication delay / corridor 中 T2MAC 略高于 RBC。
3. **观察延迟下优势来自 RSSM-style latent dynamics**：当新观测没到时，projector 可以从历史状态预测当前 latent，减少短期感知空窗。
4. **复合 information delay 下优势最清楚**：baseline 通常在 Level A / B 信息延迟中大幅掉分，RBC 在多数任务保持最优或第一梯队，说明 observation compensation 与 communication/intent compensation 形成协同，而不是简单叠加。
5. **Intent 模块是主要贡献之一**：消融中 w/o E 在延迟环境下降最明显，说明纯 belief reconstruction 不足以保证队友间行动同步。

---

## 如何理解 RBC 的核心机制

### 1. RBC 不是普通的“预测当前状态”

许多 delay compensation 方法会在当前时刻预测缺失观测或等待消息。RBC 的不同点在于：当真正的历史信息到达后，它会修正过去的 latent trajectory。这类似在 latent space 中做在线 smoothing，而不是只做 filtering。这个设计更适合异步系统，因为延迟信息并非永远不可见，只是晚到。

### 2. 它把通信内容从 observation feature 提升到了 intent

通信消息如果只表示“我看到了什么”，在延迟下很快失效；intent 则表示“我接下来倾向于做什么”，时间尺度更接近协同决策。RBC 通过 $q_{\epsilon}(e\mid b,a)$ 让 intent 与行动绑定，因此 message aggregation 能直接服务于联合行动一致性。

### 3. 它的隐含假设是共享动力学模型足够可靠

回滚重建依赖 learned latent dynamics。如果环境变化过快、动作影响高度非线性、或者训练分布无法覆盖测试延迟分布，projector 的误差可能积累。文章结果显示在 SMAC/SMACv2 中可行，但实际机器人、多机系统中需要重新验证。

### 4. 它更像模型辅助的 communication MARL，而不是纯 model-free MARL

虽然最终仍用 TD loss 和 mixing network 训练 value function，但 $h,z$ 的设计、重建损失、projector KL 都让方法具有 model-based representation 的味道。它没有显式学习环境状态转移 $P(s'\mid s,a)$，但在 latent belief 上学习了可 rollout 的动态。

---

## 批判性思考

### 优点

1. **问题定义准确**：把 observation delay 与 communication delay 的耦合单独命名为 information delay，这是比单一延迟更贴近真实系统的抽象。
2. **机制闭环完整**：有输入编码、缺失时预测、迟到后回滚修正、队友 intent 估计、attention 聚合、全局 value factorization，设计链路完整。
3. **实验维度较全面**：同时覆盖 SMAC、SMACv2、无延迟、单独延迟、复合延迟和消融。
4. **消融支持关键模块**：w/o intent 和 w/o latent loss 都掉分，说明两个辅助目标不是装饰性模块。

### 局限性

1. **作者匿名且代码/超参细节不足**：PDF 正文没有明确代码链接，Appendix 也没有完整训练超参数和硬件细节；复现难度较高。
2. **延迟建模偏理想化**：延迟用正态分布建模，但真实网络延迟可能长尾、突发、丢包、队列阻塞，且不同 agent/链路相关性更强。
3. **训练在无延迟、评估在延迟的设定需要进一步说明**：文章说所有模型在 no-delay 下训练，再在延迟 regime 下评估；RBC 的模块如何在训练期学会 delay compensation，需要更清楚的实现细节。
4. **回滚重建的计算成本没有讨论充分**：如果延迟跨度大或 agent 数多，多步 reconstruction 可能增加在线推理成本。
5. **结果中部分无延迟任务并非 RBC 最强**：例如 No Delay 下 MMM2 MAIC 高于 RBC，corridor MASIA/QMIX 高于 RBC；RBC 的价值主要在延迟鲁棒性，不应被解读为所有正常 MARL 任务的绝对 SOTA。

### 我认为最值得深读的点

1. **公式 7 的回滚重建递推**：这是 RBC 区分于普通 delay compensation 的核心。
2. **公式 8 的 intent KL loss**：它解释了 intent 为什么不是任意 latent，而是和 action 强绑定。
3. **Table 1/2 中 MMM2 与 corridor 的差距**：这些地图对时序协同更敏感，最能体现 information delay 的破坏性。
4. **训练设定与实现细节**：如果后续想复现，必须确认 delay 是否只在 eval 加入、训练中是否模拟过 delayed input、以及 replay buffer 如何保存历史 belief/action 用于 reconstruction。

---

## 与已有工作的关系

### Related Work 的两条线索

论文的 Related Work 实际上把 RBC 放在两条研究线之间：一条是 **communication MARL**，另一条是 **delay-aware MARL**。RBC 的定位不是重新发明通信协议，也不是只处理某一种延迟，而是把二者合在一起：在通信存在且通信可能过期的情况下，维护实时 belief 并推断队友当前意图。

### 1. Communication in MARL：通信解决协作，但通常默认即时

这条线的共同目标是让 agent 通过消息共享局部信息，弥补局部可观测性带来的协作困难。论文列出的代表工作大致可以分成几类：

- [[TarMAC]]：用 attention 让 agent 动态关注更重要的队友消息。
- [[SchedNet]] 与 [[T2MAC]]：关注“什么时候通信”，前者根据局部观测重要性调度广播，后者做选择性参与和证据驱动整合。
- [[Intent Sharing]]：关注“通信什么”，让 agent 发送高层未来计划或 intent。
- [[MASIA]]：用 permutation/spatial invariant 的注意力机制，在大规模空间任务中稳定聚合队友信息。
- [[NDQ]]：用信息论原则减少消息冗余，让通信更高效。
- [[MAIC]]：发送 incentive message，直接影响队友的 action value。
- [[CACOM]]：用两阶段 context-aware protocol，在带宽受限场景中生成个性化消息。
- [[RGMComm]]：通过最小化 return gap 来约束通信策略与理想策略之间的差距。

这些工作说明通信确实能提升合作，但论文指出它们大多隐含一个强假设：消息传输是即时的，或者至少没有系统性处理通信延迟。因此，一旦消息晚到，模型可能仍会把 stale message 当作当前可靠信息。

### 2. Delay in MARL：已有方法处理延迟，但多半分开处理

第二条线直接研究延迟决策。论文提到的代表工作包括：

- [[DAMARL]]：提出 Delay-Aware Markov Game，通过把动作历史并入状态来维持 Markov property，主要处理 delayed decision process。
- [[PaperNotes/Multi_Agent_RL/RDC|RDC]]：把 delayed observation 形式化为 DSID-POMDP，用于补偿观察延迟造成的性能下降。
- [[DACOM]]：面向 communication delay，让 agent 在等待消息和承担时间成本之间权衡。
- [[PaperNotes/Multi_Agent_RL/CoDe|CoDe]]：把消息构造成 future intent expression，并通过 intent 与 timeliness 的 dual alignment 同步异步信息。

这些方法已经能处理异步信息，但论文认为它们通常只处理某一种延迟：要么偏 observation delay，要么偏 communication delay。RBC 的切入点是二者同时存在时的耦合效应：队友消息不仅传得慢，而且消息生成时就可能已经基于过期观测。这个“源头陈旧 + 传输陈旧”的组合，就是论文命名为 [[Information Delay]] 的问题。

### RBC 相对这些工作的差异

- 相比一般 communication MARL，RBC 不默认消息即时可信，而是把收到的队友信息放进 delayed belief reconstruction 和 intent inference 中重新解释。
- 相比只处理 observation delay 的方法，RBC 还显式建模队友消息 $\tilde{m}_{\cdot i,t}$ 对 belief 的污染。
- 相比只处理 communication delay 的方法，RBC 不只对齐消息到达时间，还追溯消息源头是否来自过期观测。
- 相比 CoDe 这类 intent-based communication，RBC 同时加入 retroactive reconstruction：延迟信息到达后会回滚到信息生成时刻，重建后续 latent trajectory。
- 在训练目标上，RBC 仍基于 [[CTDE]] 和 value factorization，使用 mixing network 形成 $Q_{tot}$；额外的 RSSM/VAE latent reconstruction、projector KL 和 intent KL loss 是为了让 belief 与 intent 在延迟环境下可补偿。

---

## 复现与实现关注点

### 需要代码里确认的问题

1. **Replay buffer 是否保存足够历史**：Retroactive Reconstruction 需要 $b_{i,t-d}$、$a_{i,t-d:t-1}$、已到达/未到达输入标记。
2. **延迟队列如何实现**：observation delay 和 communication delay 是否分别排队，information delay 是否模拟消息基于 stale observation 生成。
3. **重建触发条件**：每次延迟信息到达都重建，还是按 batch / fixed interval 重建。
4. **projector 与 posterior 的参数是否共享**：文中都写 $\phi$，实现中可能共享 encoder trunk 或使用独立 head。
5. **intent 的训练目标是否稳定**：KL 方向为 $D_{KL}(q_{\epsilon}\|p_{\varphi})$，需要看是否 stop-gradient、是否重参数采样、是否有 entropy control。
6. **online inference 成本**：多 agent、多 step reconstruction 的复杂度随最大 delay 增长。

### 可能的实现骨架

```text
for each env step t:
  receive delayed observations/messages
  if current input missing:
    z_hat_t ~ q_proj(z | h_t)
    b_hat_t = (h_t, z_hat_t)
  if delayed x_{t-d} arrives:
    restore b_{t-d}
    for k in t-d ... t-1:
      h'_{k+1} = GRU(h'_k, z'_k, a_k)
      if x_{k+1} arrived:
        z'_{k+1} ~ q_phi(z | h'_{k+1}, x_{k+1})
      else:
        z'_{k+1} ~ q_proj(z | h'_{k+1})
  e_i = IntentEncoder(b_i)
  send/receive intents
  e_final = e_i + Attention(e_i, teammate_intents)
  choose action by Q_i(concat(h_i, z_i, e_final))
```

---

## 速查卡片

> [!summary] RBC
> - **核心问题**：观察延迟与通信延迟叠加后，agent 的 belief state 同时受到本地感知过期和队友消息过期污染。
> - **核心方法**：用 RSSM/VAE latent belief 表示状态；缺信息时用 projector 预测；迟到信息到达后回滚并多步重建；再用 intent inference 和 attention 聚合队友短期计划。
> - **关键结果**：在 SMAC/SMACv2 的 information delay Level A/B 下，RBC 多数任务为最优或第一梯队，尤其 MMM2 与 corridor 优势明显。
> - **最该警惕**：训练/评估 delay 设定、重建计算成本、真实系统长尾延迟与丢包、代码和超参缺失。

---

## 关联笔记

### 方法相关

- [[Multi-Agent Reinforcement Learning]]：本文主问题域。
- [[Information Delay]]：本文核心问题定义。
- [[Belief State]]：RBC 要补偿和重建的对象。
- [[Retroactive Reconstruction]]：RBC 的核心机制。
- [[Intent Inference]]：RBC 的关键协同模块。
- [[Recurrent State-Space Model]]：latent dynamics 建模基础。
- [[Variational Autoencoder]]：posterior latent 与 reconstruction loss 基础。
- [[Attention Mechanism]]：队友 intent 聚合方式。
- [[CTDE]]：训练执行范式。
- [[QMIX]]：value factorization baseline。

### 数据/评测相关

- [[SMAC]]：主要实验 benchmark。
- [[SMACv2]]：更动态、更异构的实验 benchmark。

---

*笔记创建时间: 2026-05-25 00:00 Asia/Shanghai*
