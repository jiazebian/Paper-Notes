---
title: "Rainbow Delay Compensation: A Multi-Agent Reinforcement Learning Framework for Mitigating Delayed Observation"
method_name: "RDC"
authors: [Songchen Fu, Siang Chen, Shaojing Zhao, Letian Bai, Hong Liang, Ta Li, Yonghong Yan]
year: 2025
venue: NeurIPS 2025
tags: [multi-agent-rl, delayed-observation, value-decomposition, compensation, distillation]
zotero_collection: _inbox
image_source: local
arxiv_html: https://arxiv.org/html/2505.03586
created: 2026-07-25
---

# 论文笔记：Rainbow Delay Compensation

## 元信息

| 项目   | 内容                                                                                                                                                                              |
| ---- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 论文   | *Rainbow Delay Compensation: A Multi-Agent Reinforcement Learning Framework for Mitigating Delayed Observation*                                                                 |
| 作者   | Songchen Fu, Siang Chen, Shaojing Zhao, Letian Bai, Hong Liang, Ta Li, Yonghong Yan                                                                                             |
| 机构   | 中国科学院声学研究所、国科大、清华大学电子工程系                                                                                                                                                        |
| 发表   | NeurIPS 2025；arXiv:2505.03586 v4（2025-11-12）                                                                                                                                    |
| 链接   | [arXiv](https://arxiv.org/abs/2505.03586) / [HTML](https://arxiv.org/html/2505.03586) / [代码](https://github.com/linkjoker1006/RDC-pymarl) / ![[RDC_2505.03586_NeurIPS2025.pdf]] |
| 对比基线 | [[QMIX]]、[[Value Decomposition Network]]（FT-QMIX、FT-VDN 实现）                                                                                                                     |

---

## 一句话总结

> RDC 将每个智能体-实体对各自独立的随机观测延迟建模为 [[DSID-POMDP]]，并以观测重建、延迟对齐 critic、actor 课程学习和策略蒸馏共同恢复延迟环境下的协作学习。

---

## 核心贡献

1. **问题建模**：提出 [[DSID-POMDP]]，显式表示同一局部观测中不同实体成分来自不同历史时刻的随机延迟。
2. **通用训练框架**：提出 RDC，将 [[Delay Compensator|补偿器]]、[[Delay-Reconciled Critic|延迟对齐 critic]]、[[Curriculum Learning|课程学习 actor]] 与 [[Policy Knowledge Distillation|知识蒸馏]]模块化组合。
3. **两种补偿范式**：Flash 直接重建当前无延迟观测；Echo 按时间步自回归推进，二者可由 [[Transformer]] 或 [[Gated Recurrent Unit|GRU]] 实现。
4. **实证覆盖**：在 [[Multi-Agent Particle Environment|MPE]] 和 [[SMAC]] 的固定/随机延迟下验证，并给出框架、网络和模块的完整消融。

---

## 问题背景

### 要解决的问题

常规 [[Multi-Agent Reinforcement Learning|MARL]] 假设局部观测与当前环境状态同步。现实中的通信、感知和传输使某一 agent 对不同队友或环境实体的观测具有不同、随时间变化的延迟；因此当前观测是多个历史时刻的拼接，破坏了策略所依赖的时序一致性与信用分配。

### 现有方法的局限

- 固定延迟的状态增广或预测方法通常把延迟视作单一常数，不能表示同一观测内的异步实体。
- 单智能体的 stochastic delay 理论不能直接解决其它策略持续变化所带来的 MARL 非平稳性。
- 仅向 critic 提供无延迟状态，或只给 actor 增加历史，都不足以让复杂 SMAC 任务稳定收敛。

### 本文的动机

训练期可取得较完整的延迟标签与全局状态，部署期只能取得延迟观测。RDC 因而将问题拆成“先估计当前观测”与“在估计误差下学习策略”，并在训练中用更高质量的信息引导最终可部署的 actor。

---

## 方法详解

### DSID-POMDP

[[DSID-POMDP]] 将 [[Delayed POMDP]] 扩展为

$$
\mathrm{DSID\text{-}POMDP}=(\mathcal I,\mathcal X,\mathcal A,\mathcal Z,\mathcal D,\mathcal P_D,\mathcal R_D,\mathcal O_D).
$$

- **实体级延迟**：$d^{ij}$ 表示 agent $i$ 观察实体 $j$ 的延迟；$\mathcal D^{ij}$ 是其条件分布。
- **扩展状态**：$\mathbf{x}=\{s_{(-T)},\ldots,s_{(-1)},s_{(0)}\}$ 保存当前和最多 $T$ 步历史状态。
- **约束**：$d_t^{ij}<\min(d_{t-1}^{ij}+1,T)$，保证后一时刻不会读到比前一时刻更旧的同一实体信息。
- **关键假设**：一个实体对外暴露的信息仅包含自身状态，因此不同实体的观测成分可以因式分解；经多跳转发或实体信息相互混合时，此假设不再成立。

### RDC 架构

![[RDC_fig2_framework.pdf]]

**Figure 2: RDC 内部结构。** 蓝色为低延迟教师，红色为学生；实线是训练流，虚线是推理流。框架为基线 MARL 增加四个模块：

1. **[[Delay Compensator|延迟补偿器]]**：以延迟观测、历史观测、历史动作和实体级延迟向量为输入，重建当前局部观测。
2. **[[Delay-Reconciled Critic|延迟对齐 critic]]**：在 [[Centralized Training with Decentralized Execution|CTDE]] 训练期使用无延迟全局状态；推理期移除。
3. **[[Curriculum Learning|Actor 课程学习]]**：从无延迟真值输入逐步退火到补偿结果，降低补偿器早期不准导致的探索失败。
4. **[[Policy Knowledge Distillation|策略知识蒸馏]]**：低延迟教师在补偿观测上监督学生的动作、价值与隐层表征。

### 观测延迟与补偿

![[RDC_fig1_dsid_pomdp.pdf]]

**Figure 1: DSID-POMDP 示例。** 左侧给出 $agent_1$ 对不同实体的延迟分布；右上角展示扩展状态中 $s_{(-1)}$ 的成分。

![[RDC_fig3_delay_process.pdf]]

**Figure 3: 异步延迟的形成和补偿。** 同一个当前观测可以混合来自步骤 0--3 的实体信息；补偿器需逐实体推进到当前时刻。

### Flash 与 Echo 补偿器

![[RDC_fig4_compensator_inputs.pdf]]

**Figure 4: 不同模式和网络的输入。** Flash 不使用图中黄色的自回归输入；Echo 将每步延迟转为二值掩码，逐步拼接预测结果。

![[RDC_fig5_flash_echo.pdf]]

**Figure 5: Flash 与 Echo 工作流。** [[Flash Compensation|Flash]] 单次前向直接输出 $T$ 步后的重建；[[Echo Compensation|Echo]] 每次生成下一步并由掩码保留已新鲜的实体分量。

- **Flash**：速度和资源开销更低，适合延迟变化小、推理时延敏感的场景；对历史长度和训练分布更敏感。
- **Echo**：自回归过程更贴近理想补偿，通常在变化或分布外延迟下泛化更强，但推理更慢。
- 两者均采用双头残差输出：离散状态用交叉熵，连续特征用 MSE；补偿器与 RL 在线同步训练，以跟随策略改变后的数据分布。

### Critic、课程与蒸馏

- 延迟对齐 critic 在集中训练中读取无延迟状态，减轻观测-奖励错配；actor 推理始终只用补偿观测。
- 对 SMAC，课程学习按线性退火逐渐降低 actor 使用无延迟真值的概率。MPE 不需要该机制，SMAC 中却是收敛所必需的。
- 教师不是 Oracle，而是在低延迟（1--3）下训练的模型；作者发现 Oracle 的无延迟输入与学生的补偿输入差异过大，反而会破坏指导。

---

## 关键公式

### [[DSID-POMDP|扩展状态转移]]

$$
\mathcal P_D(\mathbf{x}'\mid\mathbf{x},\mathbf a)
=\mathcal P(s'\mid s,\mathbf a)
\prod_{t=1}^{T}\delta\bigl({s'}_{(-t)}-s_{(-t+1)}\bigr).
$$

**含义**：当前状态按原 POMDP 转移，历史队列确定性左移。$\delta$ 为 Dirac delta，$T$ 为最大延迟。

### [[DSID-POMDP|实体级观测分布]]

$$
\mathcal O_D(\mathbf z\mid\mathbf x)=
\prod_{i\in\mathcal I}\prod_{j\in\mathcal I_D}
\sum_{t=0}^{T}p(d^{ij}=t)\delta\bigl(z^{ij}-s_{(-t)}^{ij}\bigr)
\mathcal O\bigl(o^{ij}=z^{ij}\mid s_{(-t)}\bigr).
$$

**含义**：对每个 agent--entity 对，先由延迟分布选择历史时刻，再由原观测模型生成分量；最后基于独立性相乘。

### [[QMIX|TD 学习目标]]

$$
\mathcal L_{\mathrm{rl}}(\theta)=
\hat{\mathbb E}_{b}\left[
\left(r+\gamma\max_{\mathbf u'}Q_{\mathrm{total}}(s',\mathbf u';\theta^-)
-Q_{\mathrm{total}}(s,\mathbf u;\theta)\right)^2
\right].
$$

**含义**：RDC 以 FT-QMIX/FT-VDN 的 TD 损失为强化学习主目标。$\theta^-$ 是目标网络参数，$b$ 是 replay batch。

### [[Delay Compensator|Flash 与 Echo 重建损失]]

$$
\mathcal L_{\mathrm{flash}}(\phi)=
\mathcal L_{\mathrm{CE}}\left(\mathbf I^T,\mathbf I(Z^{T_{\mathrm{GT}}}-Z)\right)
+\mathcal L_{\mathrm{MSE}}\left(\mathbf F^T,\mathbf F(Z^{T_{\mathrm{GT}}}-Z)\right),
$$

$$
\mathcal L_{\mathrm{echo}}(\phi)=\frac{1}{T}\sum_{k=1}^{T}\left[
\mathcal L_{\mathrm{CE}}\left(\mathbf I^k,\mathbf I(Z^{k_{\mathrm{GT}}}-Z^{k-1})\right)
+\mathcal L_{\mathrm{MSE}}\left(\mathbf F^k,\mathbf F(Z^{k_{\mathrm{GT}}}-Z^{k-1})\right)
\right].
$$

**含义**：$\mathbf I(\cdot)$、$\mathbf F(\cdot)$ 分别抽取离散与浮点特征；Flash 直接监督终点，Echo 对每个补偿步平均监督。

### [[Policy Knowledge Distillation|蒸馏与总目标]]

$$
\mathcal L_{\mathrm{kd}}(\theta_s)=
\mathcal L_{\mathrm{CE}}(action_t,action_s)
+\beta_1\mathcal L_{\mathrm{MSE}}(Q_t,Q_s)
+\beta_2\mathcal L_{\mathrm{MSE}}(\theta_t^c,\theta_s^c),
$$

$$
\mathcal L_{\mathrm{rdc\_rl}}(\theta_s)=
\alpha\mathcal L_{\mathrm{rl}}(\theta_s)+(1-\alpha)\mathcal L_{\mathrm{kd}}(\theta_s).
$$

**含义**：教师 $t$ 与学生 $s$ 对齐动作、价值和 critic 特征；$\alpha$ 控制 RL 与蒸馏的权重。

---

## 实验

### 数据集与设置

| 基准 | 场景 | 指标 | 延迟设置 |
| --- | --- | --- | --- |
| [[Multi-Agent Particle Environment|MPE]] | simple-tag、simple-spread、simple-reference | episode reward | 固定 0/3/6/9/12；随机 3--9、6--12 |
| [[SMAC]] | 3s_vs_5z、5m_vs_6m、6h_vs_8z | win rate 与 reward | 固定 0/2/4/6/8；随机 0--6、3--9 |

- 每 10,000 个训练步测试一次，MPE/SMAC 分别测试 64/32 episode；最终每个延迟设置测试 1,280 episode。
- 使用 NVIDIA A30（约 24 GB）。Transformer-Echo 的平均训练时间为 MPE 23.8 h、SMAC 58.3 h；Flash 为 10.8 h、34.5 h。
- actor 是 GRU，QMIX critic 使用两层 hypernetwork；replay buffer 为 5,000，MPE/SMAC batch size 为 32/128。

### 训练和泛化图

![[RDC_fig6_mpe_training.pdf]]

**Figure 6: MPE 训练曲线。** 仅 Base 在延迟观测下显著退化；组合补偿、DR、历史和 KD 后更快接近 Oracle。

![[RDC_fig7_smac_training.pdf]]

**Figure 7: SMAC 训练曲线。** 复杂任务中，Base 及仅加 DR/C 的方案常无法起效；RDC 组合模块改善收敛。

![[RDC_fig8_mpe_fixed_delay.pdf]]

**Figure 8: MPE 固定延迟。** RDC 在 SPREAD 与 REFERENCE 中随延迟上升仍保持较稳定回报。

![[RDC_fig9_smac_fixed_delay.pdf]]

**Figure 9: SMAC 固定延迟。** SMAC 对延迟更敏感，Echo/Flash+DR+H+KD 明显优于非补偿基线，但高延迟仍迅速下降。

![[RDC_fig10_mpe_unfixed_delay.pdf]]

**Figure 10: MPE 随机延迟。** Transformer 补偿器在训练分布内及半分布外区间均保持接近 Oracle 的表现。

![[RDC_fig11_delay_distributions.pdf]]

**Figure 11: 延迟分布外泛化。** 训练用均匀分布，测试用 Binomial、Poisson 和 Normal；补偿过程不依赖已知分布，故波动有限。

![[RDC_fig12_history_length.pdf]]

**Figure 12: 历史长度。** Flash 对历史长度更敏感，显示出较强的训练分布拟合；在 TAG、固定延迟 6 时 Echo/Flash 推理约为 0.02/0.004 秒。

![[RDC_fig13_long_training.pdf]]

**Figure 13: 延长训练。** 给 Oracle、Base、Base-DR 额外 10M step 后，零延迟 Oracle 回到上界，解释 RDC 超过原 Oracle 的原因是低延迟教师增加了等价训练预算。

### 附录图

![[RDC_figC1_delay_filters.pdf]]

**Figure C1: 延迟过滤器。** 在 SMAC 6h_vs_8z 和 MPE simple-tag 中，通过维护无延迟观测历史实现 none/fixed/partially-fixed/unfixed 四种模式；只延迟敌方和友方实体特征，自身与移动特征实时更新。

![[RDC_figC2_compensator_io.pdf]]

**Figure C2: 补偿器输入输出。** 覆盖 Flash/Echo 是否使用历史的四种构造；补偿标签来自保存的无延迟观测，Echo 用 mask 防止已补偿内容的误差传播。

![[RDC_figD1_mpe_fixed_architectures.pdf]]

**Figure D1: MPE 固定延迟下的基线与网络对比。** FT-QMIX 通常优于 FT-VDN，Transformer 通常优于 GRU。

![[RDC_figD2_mpe_unfixed_architectures.pdf]]

**Figure D2: MPE 随机延迟下的基线与网络对比。** Echo 的可变延迟能力更强，FT-VDN 也能从 RDC 获益。

![[RDC_figD3_smac_fixed_architectures.pdf]]

**Figure D3: SMAC 固定延迟下的补偿网络对比。** Transformer 除 5m_vs_6m 外通常更强。

![[RDC_figD4_smac_unfixed_architectures.pdf]]

**Figure D4: SMAC 随机延迟下的补偿网络对比。** SMAC 的架构差异和高延迟退化更明显。

![[RDC_figD5_mpe_observation_loss.pdf]]

**Figure D5: MPE 观测损失。** 使用历史的 Flash 重建误差最低；KD 的收益不能仅由补偿误差下降解释。

![[RDC_figD6_smac_observation_loss.pdf]]

**Figure D6: SMAC 观测损失。** Base 误差约 0.1--0.2；Flash 在 REFERENCE、5m_vs_6m 上明显优于 Echo。

### 完整实验表格

缩写：C 为 curriculum actor，DR 为 delay-reconciled critic，H 为 history input，KD 为 knowledge distillation，TF 为 teacher forcing。以下嵌入的附表逐行保留论文 Table 1--9 的全部参数与数值（含固定/随机延迟的 MPE、SMAC reward 与 win rate）。

![[RDC_tables]]

### 结果解读

1. **补偿是必要条件，但不是充分条件**：Base+DR 或 Base+C 的收益有限；历史输入让 Flash 显著改善，而 KD 继续提升最终策略质量。
2. **MPE 与 SMAC 的差异**：MPE 中完整 RDC 对延迟和分布变化具有强鲁棒性；SMAC 在 5m_vs_6m、6h_vs_8z 的大延迟下仍快速退化。
3. **Flash/Echo 权衡**：Flash 高效且在训练延迟附近表现好；Echo 更适合变化/未知或分布外的延迟，但代价是顺序推理和更长训练。
4. **教师训练预算需公平比较**：RDC 的低延迟教师预训练相当于额外信息与训练量；作者通过加长 Oracle 训练验证，零延迟 Oracle 仍是合理上界。

---

## 批判性思考

### 优点

1. 将“每个实体、每个 agent 的随机异步延迟”提升为清晰的概率模型，而不是将延迟简化为全局常数。
2. RDC 与 CTDE、VDN/QMIX 解耦，补偿器、critic 和蒸馏模块可按算法和场景选择。
3. 实验包含训练曲线、固定/随机延迟、分布迁移、历史长度、网络/基线消融，诊断信息充分。

### 局限性

1. DSID-POMDP 假定实体信息独立且不经其它实体转发；多跳通信、融合传感或拥塞干扰会破坏因式分解。
2. SMAC 高延迟与复杂场景泛化仍差，说明仅依赖单 agent 视角的补偿器难以建模所有 agent 对环境的耦合影响。
3. 需要延迟真值和无延迟观测来在线监督补偿器，并需要低延迟教师预训练；真实系统中这些训练信号和预算未必可得。
4. 尽管共享网络参数避免网络数随 agent 数增长，输入维度仍随 agent/实体数线性增长。

### 潜在改进方向

1. 构造显式建模实体交互、通信路由和不确定性的图时空世界模型，而非各实体近似独立补偿。
2. 用置信度或不确定性校准来控制 critic/actor 对补偿观测的信任程度。
3. 评估没有可用无延迟标签、在线延迟分布突变、真实通信丢包和多跳消息转发下的性能。

### 可复现性评估

- [x] 代码开源：<https://github.com/linkjoker1006/RDC-pymarl>
- [ ] 预训练模型：仓库未提供
- [x] 训练细节完整：附录给出环境、训练与延迟参数
- [x] 数据集可获取：MPE、SMAC 为公开基准

---

## 关联笔记

### 基于
- [[Delayed POMDP]]：RDC 的随机延迟建模出发点。
- [[QMIX]]：主实验使用的价值分解基线。
- [[Multi-Agent Reinforcement Learning]]：RDC 所在的协作学习设定。

### 方法相关
- [[DSID-POMDP]]：实体级随机延迟的形式化定义。
- [[Delay Compensator]]：核心观测重建组件。
- [[Delay-Reconciled Critic]]：训练期使用无延迟状态。
- [[Policy Knowledge Distillation]]：低延迟教师指导学生策略。

### 硬件/数据相关
- [[Multi-Agent Particle Environment]]：三项连续协作/竞争实验。
- [[SMAC]]：StarCraft II 的高复杂度协作战斗基准。

---

## 速查卡片

> [!summary] Rainbow Delay Compensation (RDC)
> - **核心**: 对实体级随机观测延迟进行在线重建，并在训练期用更完整的信息对齐策略学习。
> - **方法**: DSID-POMDP + Flash/Echo compensator + DR critic + curriculum + KD。
> - **结果**: MPE 中接近无延迟表现；SMAC 中显著改善但高延迟泛化仍有限。
> - **代码**: https://github.com/linkjoker1006/RDC-pymarl

*笔记创建时间: 2026-07-25*
