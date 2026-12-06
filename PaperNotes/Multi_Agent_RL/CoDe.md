---
title: "CoDe: Communication Delay-Tolerant Multi-Agent Collaboration via Dual Alignment of Intent and Timeliness"
method_name: "CoDe"
authors: [Shoucheng Song, Youfang Lin, Sheng Han, Chang Yao, Hao Wu, Shuo Wang, Kai Lv]
year: 2025
venue: AAAI 2025
tags: [multi-agent-reinforcement-learning, communication-delay, asynchronous-communication, intent-alignment, qmix]
zotero_collection: _inbox
image_source: local
arxiv_html: https://arxiv.org/html/2501.05207
created: 2026-05-30
updated: 2026-05-30
---

# 论文笔记：CoDe

> 完整标题：CoDe: Communication Delay-Tolerant Multi-Agent Collaboration via Dual Alignment of Intent and Timeliness

## 元信息

| 项目     | 内容                                                                                                  |     |
| ------ | --------------------------------------------------------------------------------------------------- | --- |
| 作者     | Shoucheng Song, Youfang Lin, Sheng Han, Chang Yao, Hao Wu, Shuo Wang, Kai Lv                        |     |
| 机构     | Beijing Jiaotong University；Beijing Key Laboratory of Traffic Data Mining and Embodied Intelligence |     |
| 会议     | AAAI 2025                                                                                           |     |
| arXiv  | https://arxiv.org/abs/2501.05207                                                                    |     |
| 本地 PDF | [CoDe_2501.05207_AAAI2025.pdf](../papers/Multi_Agent_RL/CoDe_2501.05207_AAAI2025.pdf)                            |     |
| 主要任务   | 带通信延迟的[[Multi-Agent Reinforcement Learning]]多智能体强化学习协作                                              |     |
| 主要证据   | Sec. 3 方法；Eq. 1-9；Fig. 1-6；Table 1-3                                                                |     |

## 0. 读前导览

这篇论文的核心不是“让 agent 说得更少”，也不是“让通信消息更抗噪”，而是处理一个更具体的问题：在真实系统里，agent 收到的消息往往不是当前时刻发出的，而是几个决策步之前发出的。论文把这种跨决策间隔的消息滞后称为[[Asynchronous Communication|异步通信]]，并指出旧消息可能比没有消息更危险，因为它会让 agent 基于过时队友状态做动作。

读这篇论文时可以抓住一条主线：**如果消息会迟到，那么消息里最好不要只装瞬时状态，而要装更稳定的未来行为意图；接收端也不能无差别融合消息，而要同时判断“这个消息和我是否相关”以及“这个消息是否太旧”。** CoDe 的两个核心设计正好对应这两个判断：发送端通过[[Future Action Inference|未来动作推断]]学到 intent，接收端通过[[Intent Alignment|意图对齐]]和[[Timeliness Alignment|时效对齐]]融合异步消息。

一句话总结：CoDe 把多智能体通信消息从“当前信息”改造成“未来意图”，再用相关性和新鲜度双重对齐，使通信型 MARL 在固定延迟和时变延迟下仍能协作。

阅读路线：先看 Fig. 1 理解为什么延迟会破坏通信，再看 Fig. 2 建立整体框架，然后按 Eq. 1-4 理解 intent 怎么学出来，按 Eq. 5-8 理解异步消息怎么融合，最后用 Table 1-3 和 Fig. 6 判断每个模块是否真的有用。

## 1. 论文要解决什么问题

论文的任务背景是[[Multi-Agent Reinforcement Learning|MARL]] 中的通信协作。每个 agent 只能看到局部观测，需要通过通信理解队友和环境，从而更好地协同动作。经典通信型 MARL 常默认通信即时到达，或者至少默认延迟短于两个连续决策之间的间隔。

CoDe 认为这个假设太强。现实里的无线、网络或分布式控制系统都有端到端通道延迟。若延迟跨过多个决策步，agent 在 $t$ 时刻收到的可能是队友在 $t-3$ 或 $t-5$ 时刻发出的消息。此时问题不只是“慢一点”，而是消息语义发生错位：队友位置、局部敌人、可行动作、意图可能已经变了。

论文在 Background 中把这个问题形式化为 [[DT-Dec-POMDP|Delay-Tolerant Dec-POMDP]]，即在 Dec-POMDP 中加入消息传递 $\mathcal{M}$ 和延迟变量 $\mathcal{D}$。它定义了两种延迟：固定延迟 $\mathcal{D}_f$ 与时变延迟 $\mathcal{D}_v$。固定延迟表示所有点对点通道都晚 $d_f$ 个决策步；时变延迟表示不同 agent、不同时间的延迟从高斯分布采样，因此接收端拿到的是多源、不同时间戳的消息。

这篇论文真正要解决的技术问题可以写成：**在训练时不显式依赖延迟、测试时出现跨决策间隔通信延迟的情况下，如何让 agent 从过时消息中仍提取对当前决策有用的信息，同时降低过时消息的误导性？**

小结：问题的关键不是有没有通信，而是通信消息在到达时是否仍然有用。CoDe 的方法全部围绕“延迟后仍有用的信息应该是什么”和“怎样选择这些信息”展开。

## 2. 为什么已有方法不够

Related Work 中作者把相关方法分成两类。第一类是通信受限 MARL，例如 NDQ、TMC、MAIC、T2MAC。这些方法关注通信带宽、稀疏连接、注意力集中或消息选择。它们能减少无效通信，但核心目标不是处理跨决策周期的消息过期。因此当消息已经迟到时，“少通信”未必能保证收到的消息仍然语义正确。

第二类是延迟强化学习方法，如 DAMARL、DATS、DA-MAVL、DACOM。这里要区分延迟类型：DAMARL 更关注 agent 与环境交互中的观测延迟，DACOM 虽然涉及通信延迟，但假设延迟短于一个决策间隔，并把等待时间纳入决策。CoDe 要处理的是更一般的情形：通道延迟超过决策间隔，消息到达时已经是历史消息。

Fig. 1 给了最直接的动机证据：作者把通信型 MARL 算法放到 [[SMAC]] 延迟环境中测试，延迟包括 0、5、无穷大和 $\mathcal{N}(5,2)$。图中表现说明通信延迟会显著破坏原有算法，甚至可能让“有通信”比“无通信”更差。这里的直觉很重要：如果 agent 收到的是错误时间点的信息，通信就从协作信号变成了误导信号。

因此，CoDe 不满足于给旧通信方法加 buffer。它认为要同时改变消息内容和消息融合方式。消息内容要从瞬时信息转向更稳定的**未来趋势**；消息融合要从普通 attention 转向同时考虑**意图相关性**和**时间新鲜度**的双重对齐。

## 3. 作者的核心直觉

第一个直觉是：**未来行为意图比瞬时观测更抗延迟。** 假设一个 agent 正准备向左绕路、传球或集中火力，即使它的位置观测已经旧了，它的短期行为趋势仍可能在几个决策步内保持一致。论文把这种趋势称为 intent。于是发送端不再只发“我现在看到了什么”，而是发“我接下来大概率要做什么”。

第二个直觉是：**延迟消息不是都没用，关键是选择。** 一个旧消息如果来自意图相近的队友，可能仍然值得参考；一个新消息如果和当前协作目标无关，也未必重要。所以接收端需要先看 intent 是否匹配，再看消息是否足够新。这就是 Fig. 2(d) 中 dual alignment 的来源。

第三个直觉是：**意图要同时满足表达性和稳定性。** 只要求稳定，所有 intent 可能塌缩成相似向量；只要求表达未来动作，intent 可能随每个时间步剧烈变化，在延迟下仍然失效。因此作者在 Sec. 3 同时设计 inference loss、continuity loss 和 KL 辅助项，对应 Eq. 1-4。

第四个直觉是：**训练可以在零延迟下进行，但表示和融合机制要能迁移到延迟测试。** 论文明确说训练阶段假设 zero channel delay，Eq. 5、Eq. 7、Eq. 8 在训练和测试会有所不同。这是一个务实选择：不需要在训练时穷举所有延迟模式，但要求学到的 intent 和 message fusion 在延迟时仍然可用。

小结：CoDe 的思想不是“预测未来动作”本身，而是把未来动作预测作为塑造通信消息的训练信号，让消息在迟到后仍保留可解释的协作含义。

## 4. 方法从直觉到算法的推演

### 4.1 先扩展问题形式：DT-Dec-POMDP

论文先把标准 Dec-POMDP 扩成 [[DT-Dec-POMDP]]。标准 Dec-POMDP 已经有 agent 集合、全局状态、局部观测、联合动作、奖励、转移和折扣因子；CoDe 额外加入 $\mathcal{M}$ 和 $\mathcal{D}$。$\mathcal{M}$ 描述 agent 之间点对点通信，$\mathcal{D}$ 描述消息延迟。

这一步的作用是把“通信延迟”从实现细节变成任务定义的一部分。这样后文就能明确区分两种测试条件：固定延迟 $d_{i,j}^t=d_f$ 和时变延迟 $d_{i,j}^t\sim\mathcal{N}(\mu,\delta)$。固定延迟考验旧消息是否仍有用；时变延迟额外考验接收端能否处理不同来源、不同时间戳的消息。

### 4.2 发送端：把历史轨迹压缩成未来意图

CoDe 的发送端从每个 agent 的历史轨迹 $\tau=\{o_i^1,o_i^2,\ldots,o_i^t\}$ 开始。这个轨迹先经过[[Gated Recurrent Unit|GRU]] 得到历史表示 $h_i^t$。然后 $h_i^t$ 与上一动作 $a_i^{t-1}$ 拼接，送入 intent encoder，输出意图分布 $\mathcal{N}(\mu_i^t,\delta_i^t)$。

这里为什么要用分布而不是直接输出一个向量？论文没有展开太多实现理由，但从 Eq. 3 的 KL 项可以看出，作者希望 intent 既可采样、可反向传播，又保持一定分布多样性。因此它使用[[Reparameterization Trick|重参数化]]得到 $e_i^t$，让梯度能从未来动作预测损失回到 encoder。

这一步的输出有两个：$h_i^t$ 表示 agent 对自身历史和局部环境的压缩理解，$e_i^t$ 表示 agent 的未来行为趋势。最终消息结构是 $\langle i,e_i^t,h_i^t,t\rangle$：谁发的、意图是什么、内容是什么、何时发出。

### 4.3 用未来动作预测逼迫 intent 有意义

如果只把 $e_i^t$ 当作任意 latent，模型可能学到无法解释的向量。CoDe 用 Eq. 1 的 [[Future Action Inference|future action inference]] 给 intent 加监督：从 $e_i^t$ 和未来观测序列出发，预测未来 $K$ 步动作。

具体地，decoder 有两个组件：GRU $\mathcal{G}$ 和动作预测网络 $\mathcal{F}$。$\mathcal{G}$ 的隐藏状态用当前历史编码 $h^t$ 初始化，之后每一步接收未来观测 $o_i^{t+k}$ 和上一步预测动作 $\hat{a}_i^{t+k-1}$；$\mathcal{F}$ 再结合 $e_i^t$ 输出动作预测。这样 $e_i^t$ 如果不包含未来趋势，就很难持续预测 $a_i^{t+1},\ldots,a_i^{t+K}$。
![[PaperNotes/papers/Multi_Agent_RL/CoDe_figures/Pasted image 20260603200949.png]]

注意这里的 intent 不是直接作为最终动作，而是作为通信消息的一部分。训练时它被 future action loss 塑形；推理时它被发送给其他 agent，用于理解发送者的后续行为。

### 4.4 用连续性损失让 intent 在短窗口内稳定

只用 Eq. 1 还不够。若未来动作预测对每个时间步都高度敏感，intent 可能随时抖动；一旦消息晚到，接收方看到的就是过期 intent。Eq. 2 的 continuity loss 直接最大化相邻 intent 的余弦相似度，让 $e_i^{t-1}$ 和 $e_i^t$ 在短时间内接近。
![[PaperNotes/papers/Multi_Agent_RL/CoDe_figures/Pasted image 20260530163812.png]]
这一步和延迟问题直接相连：延迟消息之所以还能被用，是因为 intent 在几个时间步内没有完全失效。换句话说，Eq. 2 是把“意图比瞬时状态慢变”这个直觉变成训练目标。

但是，过强的连续性会让所有 intent 变得相似，降低探索和区分能力。因此 Eq. 3 加入 KL 辅助项，把 intent 分布和标准正态联系起来，防止分布过窄。
![[PaperNotes/papers/Multi_Agent_RL/CoDe_figures/Pasted image 20260530163935.png]]
Eq. 4 再用权重 $\lambda_{inf},\lambda_c,\lambda_k$ 合并三个目标。
![[PaperNotes/papers/Multi_Agent_RL/CoDe_figures/Pasted image 20260530163955.png]]
### 4.5 接收端：先按意图相关性选消息

接收端的问题是：当前 agent $i$ 收到多个其他 agent 的异步消息，哪些应该影响自己的动作？CoDe 的第一层回答是[[Intent Alignment|意图对齐]]。它把接收者的 intent $e_i$ 当作 query，把发送者 intent $e_j$ 当作 key，把发送者的 $(e_j,h_j)$ 当作 value。

Eq. 5 是标准 scaled dot-product attention 的变体。若 $e_i$ 与 $e_j$ 在投影空间中更相似，$\alpha_{i,j}$ 就更大，说明 agent $j$ 的消息更值得 agent $i$ 关注。这一步解决的是“相关性”问题：旧消息不一定无用，关键看它是否和我当前意图相关。
![[PaperNotes/papers/Multi_Agent_RL/CoDe_figures/Pasted image 20260530164409.png]]
Eq. 6 又加入注意力熵正则。它的意图是让注意力更集中，减少“所有消息都平均听一点”的不确定状态。对通信来说，这相当于鼓励 agent 明确选择关键通信对象。
![[PaperNotes/papers/Multi_Agent_RL/CoDe_figures/Pasted image 20260530164431.png]]
### 4.6 再按时效性降低过期消息影响

只做 intent alignment 仍有风险：一个很旧的 intent 可能当时相关，但发送者现在已经改变计划。于是 CoDe 用 Eq. 7 做[[Timeliness Alignment|时效对齐]]，把 $\alpha_{i,j}$ 乘上 $\gamma_T^{\Delta t}$。
![[PaperNotes/papers/Multi_Agent_RL/CoDe_figures/Pasted image 20260530164640.png]]
这里 $\Delta t$ 是消息从发送到当前的时间间隔。若消息越旧，$\gamma_T^{\Delta t}$ 越小，最终权重 $\hat{\alpha}_{i,j}$ 越低。这一步解决的是“新鲜度”问题：相关但过期的消息应该被折扣。

最后 Eq. 8 用 $\hat{\alpha}_{i,j}$ 加权融合所有发送者的 $(e_j,h_j)$，得到 $c_i^t$。本地动作价值 $Q_i(\cdots)$ 同时接收自身消息 $m_i^t$ 和融合消息 $c_i^t$。再通过 [[QMIX]] mixing network 得到 $Q_{tot}$，用标准 [[Temporal Difference Learning|TD]] 目标训练。
![[PaperNotes/papers/Multi_Agent_RL/CoDe_figures/Pasted image 20260530164746.png]]
![[PaperNotes/papers/Multi_Agent_RL/CoDe_figures/Pasted image 20260530164826.png]]
### 4.7 训练和测试的实际流程

训练时，论文假设 zero channel delay。这意味着每个 agent 可以用当前消息训练 intent 和 attention。测试时，agent 同时扮演发送者和接收者：每一步先观察 $o_i^t$，更新 $h_i^t$ 和 $e_i^t$，广播 $m_i^t$；另一方面维护消息 buffer，保存其他 agent 最近到达的消息，用 dual alignment 融合 $m_{-i}^{?<t}$。

论文还处理了 out-of-time-order messages：如果更旧时间戳的消息在较新消息之后才到达，就丢弃旧消息；如果没有新消息，则用最近可用消息。这部分在 Experiments 的 delayed setting 描述中出现，是测试公平性的重要细节。

小结：从输入到输出，CoDe 的信息流是：局部历史 $\tau$ -> 历史编码 $h_i^t$ -> 意图分布 -> 意图 $e_i^t$ -> 消息 $\langle i,e_i^t,h_i^t,t\rangle$ -> buffer 中异步消息 -> intent alignment -> timeliness alignment -> 融合消息 $c_i^t$ -> 本地 $Q_i$ -> $Q_{tot}$。

## 5. 关键公式逐步拆解

### 5.1 Eq. 0: [[DT-Dec-POMDP|延迟容忍 Dec-POMDP]]

**前置问题**：标准 Dec-POMDP 没有把通信延迟写进问题定义，因此无法区分无延迟、固定延迟和时变延迟。

$$
\left\langle \mathcal{N}, \mathcal{S}, \Omega, \mathcal{O}, \mathcal{A}, \mathcal{R},\mathcal{P}, \gamma, \mathcal{M}, \mathcal{D} \right\rangle
$$

**逐项解释**：$\mathcal{N}$ 是 agent 集合；$\mathcal{S}$ 是全局状态；$\mathcal{O}$ 与 $\Omega$ 是局部观测空间和观测函数；$\mathcal{A}$、$\mathcal{R}$、$\mathcal{P}$、$\gamma$ 分别是联合动作、奖励、转移和折扣；$\mathcal{M}$ 是点对点消息传递；$\mathcal{D}$ 是通道延迟。

**作用**：它把通信延迟从实现细节提升为任务变量，后续所有方法都围绕如何处理 $\mathcal{D}$ 展开。

### 5.2 Eq. 1: 延迟设置

**前置问题**：延迟有不同难度。固定延迟让消息同步过期，时变延迟让消息来源时间不同。

$$
\mathcal{D}_f: \forall_{i,j,t}\; d_{i,j}^t=d_f,
\qquad
\mathcal{D}_v: d_{i,j}^t \sim \mathcal{N}(\mu,\delta)
$$

**逐项解释**：$d_{i,j}^t$ 是 $i$ 到 $j$ 在时刻 $t$ 的延迟；$d_f$ 是固定值；$\mathcal{N}(\mu,\delta)$ 是预设高斯延迟分布。

**实现含义**：测试时作者分别用固定延迟 $3$、$5$ 和高斯延迟 $\mathcal{N}(3,2)$、$\mathcal{N}(5,2)$。固定延迟下所有消息同样旧，timeliness alignment 难以区分来源；时变延迟下它更有发挥空间。

### 5.3 Eq. 2: [[Future Action Inference|未来动作推断损失]]

**前置问题**：如何让 intent 真正表示“未来行为趋势”，而不是任意 latent？作者让 intent 参与预测未来动作。

$$
\begin{aligned}
\mathcal{L}_{inf} = &\; \mathbb{E}_{\mathbf{\tau} \sim \mathcal{B}}\left[ \sum_{k=1}^{K-1} \left\| \mathcal{F}(e_i^t, \mathcal{G}(o_i^{t+k}, \hat{a}_i^{t+k-1})), a_i^{t+k} \right\| \right. \\
&\left. + \left\| \mathcal{F}(e_i^t, \mathcal{G}(o_i^t, a_i^{t-1})), a_i^t \right\| \right].
\end{aligned}
$$

**符号流向**：$\tau\sim\mathcal{B}$ 来自 replay buffer；$e_i^t$ 来自 intent encoder；$o_i^{t+k}$ 是未来观测；$\hat{a}_i^{t+k-1}$ 是上一预测动作；$\mathcal{G}$ 更新解码状态；$\mathcal{F}$ 输出动作预测。

**逐项解释**：第二项先用当前观测 $o_i^t$ 和上一真实动作 $a_i^{t-1}$ 预测当前动作 $a_i^t$；求和项再滚动预测未来 $K-1$ 步。离散动作中 $\|\cdot,\cdot\|$ 是交叉熵，连续动作中是 MSE。

**作用**：如果 $e_i^t$ 不包含未来趋势，decoder 很难预测后续动作。因此 Eq. 1 把“意图应表达未来行为”变成可优化目标。

**失效边界**：这个公式依赖未来 $K$ 步动作仍然能由当前 intent 概括。若环境变化太快或延迟超过 intent 稳定窗口，intent 仍会过期。

### 5.4 Eq. 3: [[Intent Inference|意图连续性损失]]

**前置问题**：未来动作预测可能让 intent 表达性强，但不保证短时间内稳定。延迟场景要求 intent 迟到后仍不过期。

$$
\mathcal{L}_c = \mathbb{E}_{\tau \sim \mathcal{B}} \left[- \frac{e_i^{t-1} \cdot e_i^t}{\|e_i^{t-1}\|\|e_i^t\|} \right]
$$

**逐项解释**：分子是相邻 intent 的点积，分母归一化成余弦相似度；负号表示最小化损失等价于最大化相似度。

**作用**：它让相邻时间步的 intent 更接近，使旧 intent 在短窗口内仍能代表发送者趋势。它直接服务于[[Communication Delay|通信延迟]]鲁棒性。

**失效边界**：如果任务本来需要频繁急转弯或快速切换目标，过强连续性可能压制真实变化。

### 5.5 Eq. 4: [[KL Divergence|KL 辅助项]]

**前置问题**：只要求连续性可能让 intent 分布塌缩，所有 agent 的 intent 都接近，导致消息没有区分度。

$$
\mathcal{L}_k = \mathbb{E}_{\tau \sim \mathcal{B}} \left[-\frac{1}{2}\sum_{i=1}^{n}\left(\delta_i^2+\mu_i^2-1-\log(\delta_i^2)\right)\right]
$$

**逐项解释**：$\mu_i$ 和 $\delta_i$ 是 intent 分布的第 $i$ 个维度参数；$n$ 是 intent 维度；该项来自与标准正态分布的 KL 形式。

**作用**：它为 intent 分布保留多样性，避免 Eq. 2 把所有 intent 压成一个平均向量。

### 5.6 Eq. 5: 意图训练总目标

**前置问题**：intent 需要同时有表达性、稳定性和分布多样性。

$$
\mathcal{L}_{int}=\lambda_{inf}\mathcal{L}_{inf}+\lambda_c\mathcal{L}_c+\lambda_k\mathcal{L}_k
$$

**逐项解释**：$\lambda_{inf}$ 控制未来动作预测；$\lambda_c$ 控制短期稳定；$\lambda_k$ 控制分布正则。

**作用**：Eq. 4 是发送端 intent learning 的总目标。Fig. 6 的消融实验正是在验证其中 inference loss 和 continuity loss 对延迟鲁棒性的影响。

### 5.7 Eq. 6: [[Attention Mechanism|意图对齐注意力]]

**前置问题**：接收方收到多个来源的异步消息，不能平均融合，需要判断谁的消息和我当前意图相关。

$$
\alpha_{i,j}=\frac{\exp\left(\frac{1}{\sqrt{d_k}}\cdot e_iW^Q\cdot(e_jW^K)^\top\right)}{\sum_{u=1}^{-i}\exp\left(\frac{1}{\sqrt{d_k}}\cdot e_iW^Q\cdot(e_uW^K)^\top\right)}
$$

**符号流向**：$e_i$ 是接收者 intent，作为 query；$e_j$ 是发送者 intent，作为 key；$W^Q,W^K$ 是线性投影；$d_k$ 是缩放维度。

**逐项解释**：分子计算 agent $i$ 和 agent $j$ 的 intent 相似度；分母对所有其他 agent 归一化；$\alpha_{i,j}$ 是 agent $j$ 的消息权重。

**作用**：它解决“哪个来源相关”的问题。Table 3 显示去掉 IA 后，1o_10b_vs_1r 从 62.1 降到 35.6，是三个对齐消融中最严重的一项。

### 5.8 Eq. 7: 注意力熵正则

**前置问题**：普通 attention 可能分布很散，导致 agent 同时听很多弱相关消息。

$$
\mathcal{L}_e=-\lambda_e\sum_{i=1}^{n}\mathcal{H}(\alpha_i.)=-\lambda_e\sum_{i\neq j}^{n}\alpha_{ij}\log\alpha_{ij}
$$

**逐项解释**：$\mathcal{H}(\alpha_i.)$ 是 agent $i$ 的注意力分布熵；$\lambda_e$ 是正则权重。

**作用**：该项鼓励注意力集中，减少不确定融合。它来自 MAIC 等注意力稀疏通信思想，但 CoDe 将其服务于 intent-based message fusion。

### 5.9 Eq. 8: [[Timeliness Alignment|时效衰减]]

**前置问题**：一个 intent 相关的消息也可能太旧。需要把时间戳纳入权重。

$$
\hat{\alpha}_{i,j}=\alpha_{i,j}\cdot \gamma_T^{\Delta t}
$$

**逐项解释**：$\alpha_{i,j}$ 来自 Eq. 5 的相关性；$\gamma_T$ 是时间折扣因子；$\Delta t$ 是消息发送时间到当前时刻的间隔。

**作用**：它解决“消息是否新鲜”的问题。时变延迟下，不同消息有不同 $\Delta t$，因此该项能区分来源；固定延迟下大家同样旧，区分度较弱，论文也用这个解释固定延迟结果略低于时变延迟的现象。

### 5.10 Eq. 9: 异步消息融合

**前置问题**：有了相关性和时效性权重后，需要把多源消息变成可供本地 Q 网络使用的上下文。

$$
c_i^t=\sum_{j=1}^{-i}\hat{\alpha}_{i,j}(e_j,h_j)W^V
$$

**逐项解释**：$(e_j,h_j)$ 是发送者意图和内容编码；$W^V$ 是 value 变换；$\hat{\alpha}_{i,j}$ 是双重对齐后的权重；$c_i^t$ 是融合消息。

**作用**：$c_i^t$ 与 agent 自身消息 $m_i^t$ 一起送入本地 $Q_i$，从而影响最终动作选择。

### 5.11 Eq. 10: 总训练目标

**前置问题**：CoDe 仍然需要完成 MARL 价值学习，同时训练 intent 和 attention。

$$
\mathcal{L}_{tot}=\mathcal{L}_{RL}+\mathcal{L}_{int}+\mathcal{L}_e
$$

**逐项解释**：$\mathcal{L}_{RL}$ 是基于 $Q_{tot}$ 的标准 TD 损失；$\mathcal{L}_{int}$ 学 intent；$\mathcal{L}_e$ 让注意力更集中。

**作用**：它说明 CoDe 不是单独训练通信模块后再拼接，而是在 [[QMIX]] 价值分解训练中联合优化。

## 6. 图表逐张精读

### Fig. 1: 延迟为什么会伤害通信型 MARL

![[PaperNotes/papers/Multi_Agent_RL/CoDe_figures/CoDe_fig1_delayed_performance.png]]

**阅读目的**：验证论文动机。若通信延迟不会明显伤害原有算法，CoDe 的问题设定就不重要。

**如何读图**：图中比较通信型 MARL 算法在不同通道延迟下的表现，延迟类型包括 0、5、无穷大和 $\mathcal{N}(5,2)$，单位是决策间隔。

**关键观察**：第一，延迟为 5 或高斯延迟时，原有通信算法性能明显下降，说明旧消息确实会误导协作。第二，无穷大延迟近似于通信完全不可用，表现可作为“通信丧失”的参照。

**论证作用**：Fig. 1 支撑 Introduction 的 claim：异步消息会造成 cognitive bias 和 collaboration breakdown。它解释了为什么本文不只研究带宽或噪声，而要研究跨决策间隔延迟。

### Fig. 2: CoDe 整体框架

![[PaperNotes/papers/Multi_Agent_RL/CoDe_figures/CoDe_fig2_framework.png]]

**阅读目的**：理解 CoDe 的信息流。它对应 Sec. 3 的方法描述，是整篇论文最重要的结构图。

**如何读图**：左侧是基于 [[QMIX]] 的训练框架；中间是 communication module；右侧拆出 intent learning 和 dual alignment。图中 $e_i^t$ 是 intent，$h_i^t$ 是历史内容，$c_i^t$ 是融合消息。

**关键观察**：第一，intent learning 不只是一个 encoder，还包括 future action decoder，用 inference loss 和 continuity loss 塑造 intent。第二，message fusion 不是一次 attention，而是先 intent alignment，再乘上 timeliness decay。

**论证作用**：Fig. 2 把论文的两条主张连接起来：发送端产生延迟后仍有意义的 intent，接收端选择相关且较新的消息。

### Fig. 3: SMAC 零延迟性能

![[PaperNotes/papers/Multi_Agent_RL/CoDe_figures/CoDe_fig3_smac_zero_delay.png]]

**阅读目的**：验证 CoDe 在没有延迟时是否也有用。否则它可能只是 delay-specific hack。

**如何读图**：每条曲线是 5 个随机种子的平均结果；最后三个地图是作者新增的通信增强地图，初始位置更随机，要求 agent 识别队友和敌人。

**关键观察**：第一，CoDe 在多数地图上采样效率和最终性能都较强。第二，在新增随机地图上，许多 baseline 难以学出有效策略，而 CoDe 更稳定。

**论证作用**：该图支持作者的观点：传递“自身未来行为意图”比直接给别人建议更适合高随机性协作探索。

### Fig. 4: GRF 与 Hallway 零延迟泛化

![[PaperNotes/papers/Multi_Agent_RL/CoDe_figures/CoDe_fig4_grf_hallway.png]]

**阅读目的**：检查 CoDe 是否只在 SMAC 有效，还是能迁移到其他协作环境。

**如何读图**：第一行是 [[Google Research Football]]，第二行是 [[Hallway]]。GRF 涉及传球等强交互动作；Hallway 要求多个 agent 同步到达目标。

**关键观察**：第一，GRF 中 CoDe 的 team scoring rate 高，说明 intent 对传球协作有帮助。第二，Hallway 中 CoDe 表现突出，说明长期行为趋势对同步任务尤其有用。

**论证作用**：Fig. 4 支持“intent-based communication 不只是 SMAC 特化技巧”的 claim。

### Fig. 5: 学到的 intent 是否真能代表未来行为

![[PaperNotes/papers/Multi_Agent_RL/CoDe_figures/CoDe_fig5_intent_visualization.png]]

**阅读目的**：验证 intent 的语义。若 intent 不能解码出合理未来动作，那么 Eq. 1 的训练目标可能只是形式上成立。

**如何读图**：图中在 Hallway 环境里把 intent 解码为未来动作序列，`L` 和 `R` 表示向左/向右，$\hat{a}^{t+?}$ 表示从时刻 $t$ 的 intent 解码出的未来动作。

**关键观察**：第一，当前位置和终点关系决定了 agent 应向左或向右，decoded actions 与这种趋势一致。第二，未来多个 step 的动作保持一致，说明 intent 有短期稳定性。

**论证作用**：Fig. 5 直接支撑“learned intent reflects future behavioral trends”的 claim。

### Fig. 6: intent 损失消融

![[PaperNotes/papers/Multi_Agent_RL/CoDe_figures/CoDe_fig6_loss_ablation.png]]

**阅读目的**：判断 inference loss 和 continuity loss 是否真的服务于延迟鲁棒性。

**如何读图**：图中 `I` 表示 inference loss，`C` 表示 continuity loss，`B` 表示二者都使用。比较无延迟和有延迟场景下去掉这些损失的影响。

**关键观察**：第一，无延迟时去掉损失影响不大，因为消息即时到达，不强依赖长期稳定 intent。第二，有延迟时任何消融都会明显退化，说明 intent 的表达性和稳定性在延迟环境中更关键。

**论证作用**：Fig. 6 是 Eq. 1 和 Eq. 2 的实验证据，说明这些损失不是装饰项，而是延迟鲁棒性的来源。

### Table 1: SMAC 固定通信延迟

| Delay | Method | 1o_2r_vs_4r | 1o_10b_vs_1r | 5z_vs_1ul | 5m_large | 1c4z_vs_1ul | 2s3z_vs_1ul |
|---|---|---:|---:|---:|---:|---:|---:|
| 3 | NDQ | 63.1 ± 7.4 | 52.0 ± 3.1 | 39.2 ± 4.5 | 39.6 ± 3.1 | 6.3 ± 1.4 | 8.2 ± 1.7 |
| 3 | TarMAC | 33.3 ± 4.5 | 47.2 ± 5.2 | 48.4 ± 7.9 | 28.2 ± 6.0 | 61.1 ± 10.5 | 43.1 ± 6.9 |
| 3 | MAIC | 48.0 ± 7.5 | 26.2 ± 8.4 | 66.8 ± 5.8 | 8.4 ± 3.4 | 14.4 ± 6.4 | 6.0 ± 3.6 |
| 3 | T2MAC | 56.3 ± 3.3 | 55.3 ± 9.1 | 43.8 ± 7.6 | 13.1 ± 5.2 | 15.3 ± 3.7 | 15.1 ± 4.4 |
| 3 | **CoDe** | 60.8 ± 7.5 | **59.3 ± 8.1** | **67.7 ± 4.3** | 33.7 ± 1.4 | **72.0 ± 5.8** | **89.3 ± 3.3** |
| 5 | NDQ | 48.2 ± 3.9 | 46.7 ± 4.5 | 37.8 ± 3.2 | 25.4 ± 4.1 | 5.5 ± 1.7 | 7.7 ± 0.8 |
| 5 | TarMAC | 24.7 ± 4.8 | 39.5 ± 6.5 | 42.7 ± 9.6 | 12.0 ± 3.7 | 56.4 ± 5.9 | 32.8 ± 5.4 |
| 5 | MAIC | 44.6 ± 5.7 | 25.1 ± 6.1 | 61.3 ± 7.2 | 6.2 ± 4.1 | 11.1 ± 5.4 | 4.6 ± 2.8 |
| 5 | T2MAC | 55.1 ± 6.4 | 43.5 ± 8.8 | 39.3 ± 6.7 | 3.5 ± 2.4 | 13.7 ± 4.5 | 17.1 ± 5.8 |
| 5 | **CoDe** | **52.3 ± 6.1** | **49.8 ± 9.3** | **68.6 ± 7.5** | **29.7 ± 2.3** | **64.0 ± 6.1** | **87.3 ± 4.9** |

**关键发现**：固定延迟 $d=5$ 时，CoDe 在 6 个地图上全部第一；$d=3$ 时在 1o_10b_vs_1r、5z_vs_1ul、1c4z_vs_1ul、2s3z_vs_1ul 第一。它在 2s3z_vs_1ul 上优势尤其大，$d=5$ 时 CoDe 是 87.3，而 TarMAC 只有 32.8，NDQ 只有 7.7。

**论证作用**：Table 1 验证 fixed-delay setting 下 CoDe 的鲁棒性。它也暴露一个 caveat：在 1o_2r_vs_4r 的 $d=3$ 上 NDQ 63.1 略高于 CoDe 60.8，在 5m_large 的 $d=3$ 上 NDQ 39.6 高于 CoDe 33.7，说明 CoDe 不是所有地图绝对领先。

### Table 2: SMAC 时变通信延迟

| Delay | Method | 1o_2r_vs_4r | 1o_10b_vs_1r | 5z_vs_1ul | 5m_large | 1c4z_vs_1ul | 2s3z_vs_1ul |
|---|---|---:|---:|---:|---:|---:|---:|
| N(3,2) | NDQ | 66.0 ± 7.8 | 59.2 ± 4.0 | 41.3 ± 6.0 | 34.8 ± 3.8 | 6.4 ± 1.3 | 8.1 ± 2.3 |
| N(3,2) | TarMAC | 47.1 ± 4.6 | 45.2 ± 5.4 | 44.7 ± 5.3 | 10.5 ± 1.6 | 48.2 ± 3.1 | 20.9 ± 2.6 |
| N(3,2) | MAIC | 49.1 ± 4.5 | 27.6 ± 4.4 | 67.7 ± 5.8 | 16.9 ± 3.8 | 14.6 ± 4.1 | 6.8 ± 1.6 |
| N(3,2) | T2MAC | 59.5 ± 4.1 | 55.1 ± 6.1 | 47.5 ± 5.3 | 15.4 ± 3.4 | 17.7 ± 3.3 | 18.0 ± 2.5 |
| N(3,2) | **CoDe** | **69.2 ± 6.3** | **62.1 ± 7.5** | **72.2 ± 4.8** | **36.7 ± 2.1** | **71.0 ± 5.3** | **88.0 ± 2.9** |
| N(5,2) | NDQ | 50.3 ± 3.1 | 50.8 ± 3.4 | 38.8 ± 6.1 | **36.7 ± 4.6** | 5.7 ± 1.2 | 7.6 ± 1.1 |
| N(5,2) | TarMAC | 38.1 ± 6.9 | 38.3 ± 4.1 | 38.5 ± 5.5 | 4.5 ± 1.4 | 49.0 ± 7.8 | 21.8 ± 2.3 |
| N(5,2) | MAIC | 44.9 ± 5.0 | 27.3 ± 4.2 | 59.6 ± 4.1 | 7.9 ± 2.1 | 14.9 ± 4.1 | 6.2 ± 4.3 |
| N(5,2) | T2MAC | 57.8 ± 6.0 | 48.1 ± 7.2 | 42.1 ± 5.0 | 6.4 ± 7.6 | 16.8 ± 2.8 | 14.9 ± 2.6 |
| N(5,2) | **CoDe** | **58.9 ± 8.5** | **54.1 ± 10.4** | **66.7 ± 5.0** | 28.3 ± 3.8 | **67.4 ± 4.6** | **88.0 ± 2.7** |

**关键发现**：$\mathcal{N}(3,2)$ 下 CoDe 六个地图全部第一；$\mathcal{N}(5,2)$ 下除 5m_large 外全部第一。2s3z_vs_1ul 上 CoDe 在两个高斯延迟设置中都达到 88.0，远高于其他方法。

**论证作用**：Table 2 是 timeliness alignment 的关键场景，因为不同消息有不同时间戳。作者在正文中指出，固定延迟下所有消息同步过期，会削弱 timeliness alignment；时变延迟下它更能区分消息新旧。

### Table 3: 对齐模块消融

| Map | CoDe | CoDe w/o IA | CoDe w/o TA | CoDe w/o DA |
|---|---:|---:|---:|---:|
| 1o_10b_vs_1r | **62.1** | 35.6 | 58.5 | 33.8 |
| 1c4z_vs_1ul | **71.0** | 60.4 | 65.8 | 59.5 |
| 2s3z_vs_1ul | **88.0** | 79.6 | 83.7 | 78.3 |

**关键发现**：去掉 IA 的退化通常比去掉 TA 更大。1o_10b_vs_1r 中 w/o IA 从 62.1 降到 35.6，而 w/o TA 仍有 58.5。去掉双重对齐 w/o DA 则进一步降到 33.8。

**论证作用**：Table 3 支持双重对齐有效，但也说明主效应更偏向 intent alignment。我的推断是：在这些 SMAC 地图中，判断“哪个队友相关”比判断“哪条消息更新”更关键；timeliness alignment 是在异步延迟条件下补充修正。

## 7. 实验如何证明方法有效

论文的实验链条围绕三个问题：第一，intent-based communication 在无延迟环境中是否也能提升性能；第二，CoDe 在固定和时变延迟中是否鲁棒；第三，学到的 intent 是否真的表达未来动作趋势。

第一个问题由 Fig. 3 和 Fig. 4 回答。Fig. 3 在 [[SMAC]] 零延迟环境中比较 CoDe 和七个 baseline，说明 CoDe 不只是延迟测试时的修补模块。Fig. 4 进一步在 [[Google Research Football]] 和 [[Hallway]] 中验证，说明 intent 在传球和同步到达这种需要时间协调的任务里有意义。

第二个问题由 Table 1 和 Table 2 回答。固定延迟中，CoDe 在 $d=5$ 所有地图第一；时变延迟中，CoDe 在 $\mathcal{N}(3,2)$ 全部第一，在 $\mathcal{N}(5,2)$ 除 5m_large 外第一。这证明它不是只适应某一个固定 delay 值，而是在不同 delay 类型下都相对稳定。

第三个问题由 Fig. 5 和 Fig. 6 回答。Fig. 5 把 intent 解码成未来动作，显示它对应 Hallway 中左右移动趋势。Fig. 6 消融 inference loss 和 continuity loss，说明这些损失在无延迟时影响小，但在延迟下非常重要。

Table 3 则把第二个问题进一步拆开：到底是 intent alignment 还是 timeliness alignment 起作用？结果显示二者都重要，但 intent alignment 更关键。这和方法直觉一致：先要知道谁的消息相关，再判断消息是否太旧。

实验设置中还有两个公平性处理值得注意。第一，零延迟比较时，baseline 使用 fully connected communication，避免因为通信结构不同造成不公平。第二，延迟比较时，作者为其他 baseline 增加存储容量，因为 CoDe 需要 message buffer；这避免 CoDe 因额外存储获得不公平优势。

## 8. 局限、假设和可复现性

**训练测试不一致**：论文训练时假设零通信延迟，测试时才加入延迟。CoDe 依赖 intent 稳定性和 dual alignment 泛化到延迟场景，但没有做 delay-aware training。若真实延迟分布比测试设置更复杂，泛化风险仍然存在。

**预测 horizon 限制**：作者在 Conclusion 中承认 CoDe 受未来动作预测长度限制，并且在更严重延迟下会困难。这里的根本原因是 intent 只保证短期未来趋势，如果消息迟到超过这个时间窗口，intent 也会过期。

**通信开销不是主目标**：CoDe 的消息包含 $e_i^t$、$h_i^t$ 和时间戳，并维护 buffer。相比稀疏通信方法，它没有把带宽、消息大小或通信频率作为主要优化目标。大规模 agent 场景下，这可能成为瓶颈。

**代码与超参可复现性**：论文主文给出核心公式、测试延迟设置、baseline 和表格结果，但我在论文页面和本地 PDF 中没有看到官方代码链接。超参数细节可能在 Appendix，但本地 AAAI PDF 主文没有完整展开。复现实验需要进一步确认代码、地图定义和 intent 维度等实现细节。

**适用边界**：CoDe 更适合“短期意图具有连续性”的协作任务，如行进、传球、同步、集火。如果任务中 agent 需要频繁快速改变目标，continuity loss 可能反而让 intent 迟钝。

## 9. 和相关工作的关系

与 NDQ、TMC、MAIC、T2MAC 相比，CoDe 不把重点放在减少通信或稀疏选择本身，而是先改变消息语义：把消息变成未来行为 intent。MAIC 的注意力熵正则给了 CoDe Eq. 6 的启发，但 CoDe 的 attention key/query 是 intent，而不是普通消息特征。

与 DAMARL 相比，CoDe 处理的是 agent-agent 通信延迟，而不是 agent-environment 观测延迟。与 DACOM 相比，CoDe 允许延迟跨过决策间隔，因此必须处理真正的 asynchronous messages。

与 [[QMIX]] 的关系是：QMIX 提供值分解主干，CoDe 提供通信模块。换句话说，CoDe 不是替代值分解，而是把 intent communication 插入到每个 agent 的局部 $Q_i$ 输入中，再由 mixing network 汇总成 $Q_{tot}$。

## 10. 速查卡片与自测问题

> [!summary] CoDe
> - **问题**: 通信消息跨决策间隔迟到，旧消息会误导多智能体协作。
> - **直觉**: 未来行为意图比瞬时状态更慢变，因此更适合在延迟信道中传递。
> - **发送端**: 用 GRU 编码历史，重参数化得到 intent，用未来动作预测和连续性损失训练。
> - **接收端**: 先做 intent alignment，再用 $\gamma_T^{\Delta t}$ 做 timeliness alignment。
> - **证据**: Table 1-2 证明延迟鲁棒性；Table 3 证明 dual alignment 有效；Fig. 6 证明 intent losses 在延迟下重要。
> - **局限**: 依赖短期 intent 稳定性，不直接优化通信预算，训练时未注入延迟。

自测问题：

1. 为什么 CoDe 认为延迟通信可能比无通信更差？请结合 Fig. 1 解释。
2. 固定延迟 $\mathcal{D}_f$ 和时变延迟 $\mathcal{D}_v$ 对 message fusion 的挑战有什么不同？
3. Eq. 1 的 inference loss 如何迫使 intent 表示未来行为趋势？
4. 为什么只用 continuity loss 可能导致 intent 分布塌缩？Eq. 3 如何缓解？
5. 在 Eq. 5 的 intent alignment 中，query、key、value 分别是什么？为什么这样设计？
6. Eq. 7 的 $\gamma_T^{\Delta t}$ 在固定延迟和时变延迟下分别有什么作用差异？
7. Table 3 中为什么 w/o IA 的退化通常比 w/o TA 更明显？这说明什么？
8. 如果把 CoDe 用到需要频繁急转弯或策略快速切换的环境，可能会遇到什么问题？

## 关联概念

- [[Multi-Agent Reinforcement Learning]]
- [[Communication Delay]]
- [[Asynchronous Communication]]
- [[DT-Dec-POMDP]]
- [[QMIX]]
- [[Future Action Inference]]
- [[Intent Inference]]
- [[Intent Alignment]]
- [[Timeliness Alignment]]
- [[Attention Mechanism]]
- [[KL Divergence]]
- [[Temporal Difference Learning]]
- [[SMAC]]
- [[Google Research Football]]
- [[Hallway]]

*笔记重生成时间: 2026-05-30 12:35:00*
