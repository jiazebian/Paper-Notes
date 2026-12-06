---
title: "VIL2C: Value-of-Information Aware Low-Latency Communication for Multi-Agent Reinforcement Learning"
method_name: "VIL2C"
authors: [Qian Zhang, Zhuo Sun, Yao Zhang, Zhiwen Yu, Bin Guo, Jun Zhang]
year: 2025
venue: arXiv
tags: [multi-agent-reinforcement-learning, communication-delay, value-of-information, resource-allocation, wireless-communication, progressive-reception]
zotero_collection: _inbox
image_source: local
arxiv_html: https://arxiv.org/html/2511.19146
created: 2026-07-25
---

# 论文笔记：VIL2C

> 完整标题：VIL2C: Value-of-Information Aware Low-Latency Communication for Multi-Agent Reinforcement Learning

## 元信息

| 项目 | 内容 |
|---|---|
| 作者 | Qian Zhang, Zhuo Sun, Yao Zhang, Zhiwen Yu, Bin Guo, Jun Zhang |
| 机构 | Northwestern Polytechnical University；Harbin Engineering University；The Hong Kong University of Science and Technology |
| 版本 | arXiv:2511.19146v2，2025-11-25 |
| 本地 PDF | [VIL2C.pdf](../papers/Multi_Agent_RL/VIL2C.pdf) |
| arXiv | https://arxiv.org/abs/2511.19146 |
| 主要任务 | 存在无线[[Communication Delay|通信延迟]]的[[Multi-Agent Reinforcement Learning|多智能体强化学习]]协作 |
| 主要证据 | Eq. (1)-(11)；Fig. 1-7；Table 1 |

## 0. 读前导览

这篇论文不再把通信延迟当作信道给定的被动约束，而是尝试主动改变不同消息的延迟分布。核心做法有两部分：发送端依据[[Value of Information|信息价值（VoI）]]分配带宽和功率，让更影响接收者决策的消息更早到达；接收端逐条处理异步到达的消息，当动作分布的熵足够低时立即停止等待。

一句话总结：**VIL2C 用“决策影响 / 传输延迟”定义 VoI，以 ResoNet 优先传输高 VoI 消息，再用渐进接收缩短不必要的等待。**

建议阅读路线：先看 Fig. 1 理解“主动调延迟”的直觉，再看 Fig. 2 和 Eq. (3)-(8) 掌握发送与接收两条路径，最后用 Fig. 3-7、Table 1 判断两部分设计各自是否有效。

## 1. 问题与动机

通信型 MARL 往往研究何时通信、和谁通信、传什么，但默认消息到达延迟由信道决定。实际系统中，延迟会同时造成两类损失：agent 等待消息时继续执行上一步动作，形成决策延迟；消息到达时语义可能已经过时，形成信息误导。尤其在自动驾驶等时间敏感任务中，一条重要消息的迟到可能比多条普通消息的迟到更致命。

DACOM 通过网络状态动态调整等待时间，[[PaperNotes/Multi_Agent_RL/CoDe|CoDe]] 用意图与时效双重对齐来利用跨决策周期的旧消息；两者都主要在接收端适应既有延迟。VIL2C 的差异是把[[Wireless Communication|无线通信]]资源配置纳入 MARL：通过带宽和发射功率改变点对点速率，从源头压低重要消息的延迟。

作者在[[Centralized Training with Decentralized Execution|集中训练、分散执行（CTDE）]]框架下实现该想法，并以 [[MAPPO]] 作为动作决策主干。论文声称通信模块与动作决策模块并行，因此原则上可接入其他 CTDE 算法，但实验只验证了 MAPPO 主干。

## 2. 核心贡献

1. **决策相关的 VoI 定义**：用接收消息前后的动作分布 [[KL Divergence|KL 散度]]衡量语义重要性，再除以传输延迟。
2. **主动延迟分布调整**：发送端联合分配带宽和功率，训练 ResoNet 在分散执行时输出近似最优资源配置。
3. **渐进接收**：接收端每到一条消息就更新动作分布，以[[Entropy|熵]]判断是否已足以可靠决策，并通过 ACK 释放剩余链路资源。
4. **理论与实验验证**：给出三个命题，并在 Predator-Prey、Cooperative Navigation 和 [[SMACv2]] 上比较多种通信基线。

## 3. 问题形式化

### 3.1 [[Da-Dec-POMDP|延迟感知 Dec-POMDP]]

论文把标准 Dec-POMDP 扩展为：

$$
G=\langle S,A,O,P,R,\Omega,N,\gamma,T\rangle.
$$

**含义**：$S,A,O,P,R,\Omega,N,\gamma$ 分别表示全局状态、联合动作、局部观测、状态转移、奖励、观测函数、agent 数量与折扣因子；$T$ 是通信延迟分布。agent $i$ 的局部观测为 $o_i^t=(o_i^{\mathrm{env}},o_i^{\mathrm{ch}})$，同时包含环境与信道信息，链路延迟满足 $\tau_{i,j}\sim T_{i,j}$。

联合策略的目标为：

$$
J(\pi)=\mathbb{E}_{\pi}\left[\sum_{t=0}^{\infty}\gamma^t r^t\right].
$$

**含义**：在策略、状态转移和随机通信延迟共同诱导的动态下，最大化期望折扣回报。

## 4. 方法详解

### 4.1 总体信息流

1. agent $i$ 从环境观测 $o_i^{\mathrm{env}}$ 编码消息 $m_i$。
2. ResoNet 读取 $(o_i^{\mathrm{env}},o_i^{\mathrm{ch}})$，为每个接收者输出带宽、功率 $(B_{i,j},P_{i,j})$。
3. 接收端把异步消息写入 buffer $\bar m_i$，用[[Attention Mechanism|注意力聚合]]与自身消息 $m_i$ 融合。
4. 聚合结果和循环隐状态进入 RNN Actor，得到离散动作分布。
5. [[Progressive Reception|渐进接收]]检查分布熵；满足阈值或达到最大等待时间时停止接收并采样动作。

### 4.2 VoI 感知发送

一条消息的语义重要性 $\xi_{i,j}$ 由它对接收者动作分布的影响决定。传输成本由延迟 $\tau_{i,j}$ 表示，因此 VoI 是单位延迟带来的决策信息价值。资源优化目标不是最大总吞吐量，而是最大化一个发送者面向所有接收者的总 VoI。

理论上，若发送者预先知道 $\xi_{i,j}$，可用[[Karush-Kuhn-Tucker Conditions|KKT 条件]]求最优带宽和功率。实际发送前无法直接得到“消息对接收者动作的影响”，因此作者在集中训练阶段用全局信息和真实重要性监督 ResoNet，执行时只输入本地环境与信道观测。

### 4.3 渐进接收

消息异步到达后，接收者每收到一条就重新计算动作分布。若动作分布已足够确定，就立即行动并发送 ACK，让仍在发送的 agent 停止传输；否则继续等下一条消息。发送端优先让高 VoI 消息到达，因此作者预期阈值会更早满足。

需要特别注意：Eq. (8) 的停止条件是 $H\le I$。按这个不等式，增大 $I$ 会让停止条件更容易满足，通常意味着**更早停止、等待更短**；论文正文却写成“更大的熵阈值会接收更多消息并等待更久”，二者方向相反。除非作者实际实现采用了不同阈值定义，否则这是方法描述中的逻辑矛盾。

### 4.4 网络结构与训练

Encoder 生成 $m_i$；接收消息经 MLP 得到 key/value，自身消息经 MLP 得到 query；注意力聚合产生 $m_i^a$，与 $m_i$ 拼接为 $m_i^c$；RNN Actor 根据 $m_i^c$ 和 $h_i^{t-1}$ 输出 Categorical 动作分布。动作网络与 ResoNet 交替更新，critic 与标准 MAPPO 相同。

## 5. 全部公式

### Eq. (1)：[[Wireless Communication|无线链路传输率]]

$$
R_{i,j}=B_{i,j}\log_2\left(
1+\frac{P_{i,j}}{10^{PL_{i,j}/10}B_{i,j}N_0}
\right).
$$

**含义**：在给定路径损耗下，带宽和发射功率共同决定 agent $i$ 到 $j$ 的传输速率。

**符号说明**：$B_{i,j}$ 为带宽（Hz）；$P_{i,j}$ 为发射功率（W）；$N_0$ 为加性白高斯噪声功率谱密度；$PL_{i,j}$ 为 dB 路径损耗。

### Eq. (2)：[[Wireless Communication|距离相关路径损耗]]

$$
PL_{i,j}=\eta\log_{10}d_{i,j}+c.
$$

**含义**：以对数距离模型描述信号传播衰减。

**符号说明**：$d_{i,j}$ 为 agent 间距离；$\eta$ 为路径损耗指数；$c$ 为固定效应偏置。论文举例自由空间 $\eta=2$、城市环境 $\eta=3.67$。

### Eq. (3)：[[Value of Information|信息价值]]

$$
\operatorname{VoI}_{i,j}=\frac{\xi_{i,j}}{\tau_{i,j}}.
$$

**含义**：消息对接收者决策的影响越大、到达越快，VoI 越高。

**符号说明**：$\xi_{i,j}$ 为语义重要性；$\tau_{i,j}$ 为通信延迟。

### Eq. (4)：[[KL Divergence|消息语义重要性]]

$$
\xi_{i,j}=D_{\mathrm{KL}}\left(
P(a_j\mid o_j,m_i)\,\|\,P(a_j\mid o_j)
\right).
$$

**含义**：比较接收者在有、无消息 $m_i$ 时的动作概率分布；变化越大，消息越重要。

**符号说明**：$a_j,o_j$ 为接收者 $j$ 的动作和观测；$m_i$ 为发送者 $i$ 的消息。

### Eq. (5)：[[Communication Delay|消息传输延迟]]

$$
\tau_{i,j}=\frac{L_i}{R_{i,j}}.
$$

**含义**：固定消息长度下，提高链路速率直接缩短传输延迟。

**符号说明**：$L_i$ 为消息 $m_i$ 的 bit 数；$R_{i,j}$ 为 Eq. (1) 的链路速率。

### Eq. (6)：[[Value of Information|VoI 感知资源分配]]

$$
\begin{aligned}
\underset{\{B_{i,j},P_{i,j}\}}{\arg\max}\quad
&\sum_{j=1}^{N_i}\operatorname{VoI}_{i,j}(B_{i,j},P_{i,j})\\
\text{s.t.}\quad
&\sum_{j=1}^{N_i}P_{i,j}\le P_{\mathrm{budget}},\\
&\sum_{j=1}^{N_i}B_{i,j}\le B_{\mathrm{budget}}.
\end{aligned}
$$

**含义**：在发送者总功率和总带宽预算下，最大化其所有链路的总 VoI。

**符号说明**：$N_i$ 为接收者数量；$P_{\mathrm{budget}},B_{\mathrm{budget}}$ 为资源预算。

### Eq. (7a)-(7b)：[[Karush-Kuhn-Tucker Conditions|最优资源的 KKT 条件]]

$$
\frac{\xi_{i,j}}{L_i}
\left(
\log_2(1+\gamma_{i,j})-
\frac{\gamma_{i,j}}{1+\gamma_{i,j}}
\right)=\lambda,
\tag{7a}
$$

$$
\frac{\xi_{i,j}\gamma_{i,j}B_{i,j}^{*}}
{L_iP_{i,j}^{*}(1+\gamma_{i,j})}=\mu.
\tag{7b}
$$

其中

$$
\gamma_{i,j}=
\frac{P_{i,j}^{*}}
{10^{PL_{i,j}/10}B_{i,j}^{*}N_0}.
$$

**含义**：命题 1 声称最优 $B_{i,j}^{*}$、$P_{i,j}^{*}$ 随重要性 $\xi_{i,j}$ 增大，从而优先压低关键消息的延迟。

**符号说明**：$\gamma_{i,j}$ 为接收信噪比形式；$\lambda,\mu$ 为带宽、功率约束的拉格朗日乘子。

### Eq. (8)：[[Entropy|渐进接收停止条件]]

$$
H\left(P(a\mid\bar m_i,m_i)\right)\le I.
$$

**含义**：buffer 中已收消息和自身消息产生的动作分布足够确定时，停止等待并采取动作。

**符号说明**：$H(\cdot)$ 为熵；$\bar m_i$ 为消息 buffer；$m_i$ 为自身消息；$I$ 为最大可接受不确定性阈值。

### Eq. (9)：[[Communication Delay|延迟下回报下界]]

$$
J\ge J_{\mathrm{opt}}-C\bar\tau.
$$

**含义**：命题 2 将通信延迟造成的累计回报损失上界为平均延迟的线性函数。

**符号说明**：$J_{\mathrm{opt}}$ 为不考虑延迟时的累计回报；$\bar\tau$ 为平均通信延迟；$C>0$ 为任务相关的延迟敏感度。

### Eq. (10)：[[Covariance|延迟重分配的回报差]]

$$
J_v-J_r=\operatorname{Cov}\left(R,e^{-\lambda\bar\tau}\right),
\qquad
\operatorname{Cov}\left(R,e^{-\lambda\bar\tau}\right)>0.
$$

**含义**：命题 3 声称 VoI 感知延迟重分配相对固有信道延迟分布带来正回报增益，且任务越延迟敏感，收益越明显。

**符号说明**：$J_v,J_r$ 分别为 VIL2C 重分配和原始延迟分布的累计回报；$R$ 为单步奖励；$\lambda$ 为延迟相关奖励折扣因子。

**记号疑点**：如果 $\bar\tau$ 真的是一个固定“平均延迟”，则 $e^{-\lambda\bar\tau}$ 是常数，与 $R$ 的协方差应为 0。该式只有在 $\bar\tau$ 实际表示随消息/轨迹变化的随机延迟，且奖励与低延迟正相关时才可能成立；正文没有澄清这一点。

### Eq. (11)：[[MAPPO|MAPPO 动作目标]]

$$
\mathcal{L}_a(\theta)=
\sum_{i=0}^{N}
\left[
\min\left(
r_iA_i,
\operatorname{clip}(r_i,1-\epsilon,1+\epsilon)A_i
\right)
\right],
$$

其中

$$
r_i=\frac{\pi(a_i\mid o_i)}{\pi_{\mathrm{old}}(a_i\mid o_i)}.
$$

**含义**：用 PPO 截断目标限制策略更新幅度。论文称其为 loss，但公式按最大化目标书写；若用梯度下降实现，通常需要取负号。

**符号说明**：$r_i$ 为新旧策略概率比；$A_i$ 为优势函数；$\epsilon$ 为截断范围。

### 未编号：ResoNet 目标

$$
\mathcal{L}_v^i(\theta)=-\sum_{j=1}^{N_i}\operatorname{VoI}_{i,j}.
$$

**含义**：最小化负总 VoI，等价于求解 Eq. (6) 的最大化目标。动作网络和每个 agent 的 ResoNet 在训练中交替更新。

## 6. 全部图表

### Figure 1：VIL2C 玩具示例

![[PaperNotes/papers/Multi_Agent_RL/VIL2C_figures/VIL2C_fig1_toy_example.png]]

**说明**：agent $i$ 同时向 $j,n$ 发送协作捕获目标 $P$ 所需的消息。箭头粗细表示资源份额；对 $j$ 更关键的消息获得更多资源、更低延迟。红点表示 $j$ 收到足够消息后提前结束接收。

### Figure 2：VIL2C 框架

![[PaperNotes/papers/Multi_Agent_RL/VIL2C_figures/VIL2C_fig2_framework.png]]

**说明**：单个 agent 包含 Encoder、ResoNet、Message Buffer、Actor、Progressive Reception 和 Sample 六部分。下方时间轴展示消息依次到达、熵阈值从不满足变为满足的接收过程。

### Figure 3：Predator-Prey 学习曲线

![[PaperNotes/papers/Multi_Agent_RL/VIL2C_figures/VIL2C_fig3_predator_prey.png]]

**说明**：VIL2C 的训练回报接近无延迟全通信 FC，并高于 DACOM、T2MAC、I2C、AVG 和无通信 MAPPO。I2C、AVG 早期明显受等待成本拖累。

### Figure 4：Cooperative Navigation 学习曲线

![[PaperNotes/papers/Multi_Agent_RL/VIL2C_figures/VIL2C_fig4_cooperative_navigation.png]]

**说明**：VIL2C 同样最接近 FC，最终回报优于其他有延迟通信方法，说明收益不限于追捕任务。

### Figure 5：SMACv2 胜率

![[PaperNotes/papers/Multi_Agent_RL/VIL2C_figures/VIL2C_fig5_smacv2_win_rates.png]]

**说明**：在 10gen_terran、10gen_protoss、10gen_zerg 三个场景中，FC 最高，VIL2C 在实际有延迟方法中最高。图中未给误差条，且不含 I2C、DACOM，因此跨基线结论弱于 Fig. 3-4。

### Figure 6：不同通信条件下的表现

![[PaperNotes/papers/Multi_Agent_RL/VIL2C_figures/VIL2C_fig6_communication_conditions.png]]

**说明**：三幅子图分别扫描带宽预算（0.5-4）、功率预算（10-30）与路径损耗指数（2-4）。VIL2C 在全范围保持最高回报，资源减少或信道恶化时退化较小。

### Figure 7：最大等待时间的影响

![[PaperNotes/papers/Multi_Agent_RL/VIL2C_figures/VIL2C_fig7_waiting_time.png]]

**说明**：VIL2C 在 25% 最大等待时间附近达到最佳，随后下降，呈现“信息收益”与“动作等待成本”的折中。注意这验证的是最大等待时间，不是 Eq. (8) 的熵阈值方向。

### Table 1：ResoNet 与 Progressive Reception 消融

| Map | VIL2C | VIL2C w/o P | VIL2C w/o R |
|---|---:|---:|---:|
| 10gen_terran | **0.55** | 0.35 | 0.28 |
| 10gen_protoss | **0.42** | 0.32 | 0.26 |
| 10gen_zerg | **0.48** | 0.28 | 0.41 |

**说明**：移除任一模块都会降低胜率。10gen_terran 和 10gen_protoss 中移除 ResoNet 更严重；10gen_zerg 中移除 Progressive Reception 更严重，说明发送端资源重分配并非在所有场景都占主导。

## 7. 实验设计与证据链

### 环境与基线

| 环境 | 设置 | 指标 |
|---|---|---|
| Predator-Prey | 4 个较慢捕食者、2 个较快猎物、2 个障碍地标；每个 agent 观测范围不同 | 平均回报 |
| Cooperative Navigation | 4 个 agent 分别占据 4 个随机初始化地标；局部可观测 | 平均回报 |
| SMACv2 | 5 个受控单位对 5 个敌人；terran/protoss/zerg 三场景 | 32 局测试平均胜率 |

基线包括无通信 MAPPO、I2C、DACOM、T2MAC、无延迟全通信 FC、平均资源分配和固定等待 AVG。I2C 与 AVG 的固定等待时间设为总时间的 30%。环境把一个决策周期拆成等待消息与执行动作两部分；等待期间继续执行上一步动作。

### 主要结论

1. **整体有效**：Fig. 3-5 显示 VIL2C 在有延迟方法中整体最优，并接近理想化 FC。
2. **资源鲁棒**：Fig. 6 显示低带宽、低功率或高路径损耗下优势仍在。
3. **存在等待折中**：Fig. 7 证明最大等待时间过长会让延迟成本反超通信收益。
4. **两模块均有贡献**：Table 1 支持 ResoNet 与渐进接收都不是冗余组件。

### 实现细节缺口

9 页版本未报告 Encoder/RNN/ResoNet 的层数与维度、优化器、学习率、batch size、训练轮数、硬件、消息长度 $L_i$、带宽/功率单位、熵阈值网格搜索结果和随机种子方差。论文也未给项目主页、代码或预训练模型链接。这些缺口使数值复现较困难。

## 8. 批判性思考

### 优点

1. 把无线资源配置与 MARL 的任务语义直接连接，优化目标比纯吞吐量或平均包延迟更贴近协作收益。
2. 发送端与接收端共同设计：高价值消息更早到达，接收者又能提前停止等待，两部分形成一致的信息流。
3. 实验覆盖任务类型、资源预算和信道条件，消融表也能分离两个核心模块的贡献。

### 局限与风险

1. **VoI 的可获得性有循环依赖**：$\xi_{i,j}$ 需要知道接收者在收到 $m_i$ 前后的动作分布，但发送时该反事实量不可得；ResoNet 的泛化质量决定整套方法能否执行，正文没有报告其预测误差或与 KKT 解的差距。
2. **Eq. (8) 的阈值解释反向**：停止条件与正文对“大阈值”的效果描述冲突，影响实现可复现性。
3. **Proposition 3 记号含混**：固定平均延迟与奖励的协方差应为零；正协方差结论需要额外随机变量与单调相关假设。
4. **理论证明不完整可审计性弱**：当前 PDF 没有附录推导，命题 1 的比例性和命题 2 的线性下界依赖哪些平滑性/奖励有界条件并不清楚。
5. **通信模型较理想化**：只考虑点到点无线传播延迟，没有网络拥塞、排队、重传、干扰与 ACK 自身的延迟/开销。
6. **规模验证有限**：最大实验只有 5 个 agent，ResoNet 面向每个接收者输出两类连续资源，复杂度与大规模网络的可扩展性未验证。
7. **缺少统计不确定性**：主要学习曲线有阴影，但 SMACv2 柱图和消融表没有误差或显著性检验。

### 潜在改进

1. 显式训练一个可校准的 $\hat\xi_{i,j}$ 预测器，并报告排序准确率、资源分配 regret 和分布外信道泛化。
2. 将排队、拥塞、干扰和 ACK 开销纳入端到端时延模型，联合学习通信对象选择、消息压缩与资源分配。
3. 用可学习停止策略替代手工熵阈值，把等待成本直接写入奖励或约束优化。
4. 重写 Proposition 3：令逐消息随机延迟 $\tau$ 而非固定 $\bar\tau$ 进入协方差，并明确正相关条件。

### 可复现性评估

- [ ] 代码开源
- [ ] 预训练模型
- [ ] 网络与训练超参数完整
- [x] PDF 可获取
- [x] 环境和主要基线明确
- [ ] 理论证明附录可获取

## 9. 与相关工作的关系

- [[PaperNotes/Multi_Agent_RL/CoDe|CoDe]]：处理跨决策周期过时消息，主要在表示和融合侧适应既有延迟；VIL2C 通过物理资源配置主动改变延迟。
- DACOM：依据网络状态调等待时间；VIL2C 的停止条件依赖当前动作不确定性，并与 VoI 发送优先级耦合。
- I2C、T2MAC：研究通信对象或内容选择；VIL2C 关注选定消息在无线链路上的带宽/功率配置。
- [[MAPPO]]：VIL2C 实验中的动作决策主干，通信模块与其交替训练。

## 10. 速查卡片

> [!summary] VIL2C
> - **问题**：通信延迟让动作等待且消息过时，关键消息迟到尤其伤害协作。
> - **发送端**：以 KL 动作分布变化衡量重要性，以 $\xi/\tau$ 定义 VoI，ResoNet 分配带宽和功率。
> - **接收端**：消息逐条到达后更新动作分布，熵低于阈值即停止等待并 ACK。
> - **证据**：三类环境整体优于有延迟基线；资源扫描显示鲁棒；消融支持两个模块。
> - **主要疑点**：VoI 的在线估计未单独验证；熵阈值解释反向；协方差定理记号不严谨；实现细节不足。

## 关联概念

- [[Multi-Agent Reinforcement Learning]]
- [[Communication Delay]]
- [[Value of Information]]
- [[Da-Dec-POMDP]]
- [[MAPPO]]
- [[Progressive Reception]]
- [[Wireless Communication]]
- [[Karush-Kuhn-Tucker Conditions]]
- [[Entropy]]
- [[KL Divergence]]
- [[Covariance]]
- [[SMACv2]]

*笔记创建时间：2026-07-25*
