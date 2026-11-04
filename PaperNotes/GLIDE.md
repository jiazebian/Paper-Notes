---
title: "GLIDE: Learning Delay Compensation for Cooperative Agents from Timely Experience"
method_name: GLIDE
authors: ["Anonymous Author(s)"]
year: 2027
venue: "AAMAS 2027 匿名投稿稿件；录用状态未核实"
submission_id: 642
tags: [multi-agent-rl, observation-delay, world-model, flow-matching, latent-generation, ttde]
zotero_collection: ""
image_source: local
created: 2026-11-04
language: zh
reading_mode: full
note_structure: contribution-centered
source_version: "用户指定本地 PDF；19 页；PDF 元数据创建时间 2026-11-03；无 arXiv 版本号"
source_sha256: 5d481bd37ed254ceeb7db0297b17d9ff1d26cde6bf69659504efaded0b9281e6
reading_scope: "正文第 1–8 页、参考文献第 8–9 页、附录 A–E 第 10–19 页；全部阅读；未运行代码或独立复现实验"
source: "assets/pdfs/AAMAS_2027_GLIDE__Learning_Delay_Compensation_for_Cooperative_Agents_from_Timely_Experience.pdf"
---

# 论文笔记：GLIDE

## 研究判断

> **判决**：值得作为“world model 如何服务于延迟条件下的决策”来学，尤其适合结合 flow matching 与 MARL 阅读；适合复现短窗口生成的因果消融，但当前稿件不足以支持对未知延迟的普遍保证或实际实时部署结论。

- **真正的新意**：论文的贡献组合是 TTDE 训练部署协议、动作条件潜空间补偿、masked causal tokenizer 与有限生成窗口，而非一种新的基础 flow matching 算法。及时轨迹提供预测监督，合成 mask 提供缺失输入训练，部署时只显式补近期缺失潜块；更旧历史由因果编码承担（Sec. 3–4、Appendix B–C）。
- **最强证据**：Table 1 中延迟 SMAC 三任务均值超过及时训练的比较方法及 GLIDE-0；Fig. 8–9 又用同一权重、同一执行轨迹的影子分支，隔离生成对潜变量误差和动作一致性的影响。8m_vs_9m 的动作一致率从 67.89% 升到 79.62%，是比单纯跨模型胜率更贴近机制的证据。
- **关键缺口与边界**：Table 1 的部分收益伴随很大跨种子方差；MPE 不全面领先。当前合法动作集合始终可见，不能把设定理解成所有实时信息都缺失。理论要求输入敏感性或动作 margin、上下文充分性等条件，没有证明训练得到的网络在任意延迟下满足它们。部分附录结果与主表不能直接对齐，且无端到端时间测量（Appendix A、B.3、C.2、E）。

## 元信息

| 项目 | 内容 |
| --- | --- |
| 完整标题 | GLIDE: Learning Delay Compensation for Cooperative Agents from Timely Experience |
| 方法名 | Generative Latent Inference for Delayed Execution |
| 作者/机构 | Anonymous Author(s)，Submission Id: 642；机构未披露 |
| 文献状态 | 本地匿名稿件，页眉为 AAMAS 2027；不能据此认定已录用 |
| 本地来源 | [[assets/pdfs/AAMAS_2027_GLIDE__Learning_Delay_Compensation_for_Cooperative_Agents_from_Timely_Experience.pdf|完整 PDF，19 页]] |
| 版本识别 | SHA-256 见 frontmatter；文件名不作为正式发表或版本号证据 |
| 作者给出的代码入口 | `https://anonymous.4open.science/r/glide_review-C325/`；原文称评估流水线和结果已提供、训练代码将在录用后发布。本次未访问或核验该仓库 |
| 本次材料范围 | 以用户指定 PDF 为唯一论文来源，未替换为其他在线版本；结论与数值均指这份稿件 |
| 分类依据 | 现有论文主笔记集中在 PaperNotes 根目录，与 RDC、RLDelayedObservations 并列，未自行新建主题分类 |

## 读前导览

> **一句话**：只用及时采集的合作轨迹训练，在部署观测到达不及时的情况下，用因果历史编码和少步条件生成补出当前潜表示，再交给固定参数的合作策略选动作。

- **任务**：每个 agent 输入已收到的局部观测、生成时间戳和自身已执行动作，输出当前合法动作；训练可用全局状态，执行不能访问其他 agent 的私有历史或真实当前观测。
- **核心变化**：把“先知道部署延迟再训练”改为 timely training + masked learning + delayed execution；合成 mask 是训练变换，不是通过实际延迟环境收集轨迹。
- **先读哪里**：按下文三个创新点依次阅读；每点就地结合机制、公式与重点证据：Fig. 3 对应协议，Fig. 4/8 对应生成补偿，Fig. 10/11 对应短窗与掩码编码。默认 GLIDE-1.2 表示 horizon h=1、refinement K=2，不是版本 1.2。

## 问题与研究缺口

### 任务定义

环境由合作 Dec-POMDP 描述，状态产生各 agent 局部观测，各自选动作后共同改变物理环境。对生成时刻为 u 的观测包，延迟为 d 时，在 u+d 才可到达；当前决策时刻 t 只能消费此前暴露给控制器的信息。两个时间不能混淆：缓存按**观测生成时间**存储，是否可见取决于**当前决策时间**。旧包后来到达，会改变其生成位置之后的因果编码，而不是被误当成当前观测。

TTDE 约束训练采集过程无观测延迟，部署的延迟分布未知且参数不再更新。它没有要求训练网络只能看到完整输入：训练更新阶段会主动遮蔽观测嵌入，同时保留及时观测作标签。因此“没有延迟训练轨迹”与“没有缺失输入训练”是不同主张，GLIDE 只满足前者（Sec. 3.1、Appendix B.1、Fig. 13）。

执行接口还有两个关键约束。第一，传输包装器暴露当前已到达且生成时间最新的包，曾经收到的历史继续保留；在首次暴露前就被更新包覆盖的旧包可能永远不进入历史。第二，SMAC 当前 legal-action mask 仍然及时可用，理论和影子分支均以相同合法动作集为条件。它限制了本文“全局部观测延迟”的含义：延迟的是观测向量，不包括这一额外实时接口（Appendix A、C.1、E.1.4）。

### 已有方法为何不足

1. **增广状态/延迟感知训练**：把延迟、缓存或历史纳入状态，通常需要代表性训练延迟。分布预设不准时不等于物理动力学变了，但策略输入分布会变。
2. **通信调度类 MARL**：通过调整消息意图、发送和等待减少陈旧信息影响。它们处理的消息时效问题与本文整条局部观测向量延迟并非同一接口；把这些方法直接放入新包装器，是迁移鲁棒性比较，不自动代表它们原设定中的最优能力。
3. **学习型补偿**：[[RDC]] 已重建延迟观测，但原接口保留自身及时信息、实体级延迟等条件与本文不同。GLIDE 同时给出及时训练适配 RDC 和原训练 RDC-ori，必须分开读。
4. **世界模型**：及时数据本来能学习动作条件预测。本文使用这一能力在策略**执行输入侧**补信息，没有像 Dreamer 那样把主要贡献设为在想象环境里训练行为（Sec. 2、4）。与 [[RLDelayedObservations]] 的共同点是潜空间时序预测；多 agent 协作、TTDE 协议和掩码 tokenizer 是这里的重点差异。

### 作者的核心直觉

延迟改变了哪些信息能被策略读取，并没有在给定相同状态与联合动作后改变物理转移核。因此，及时轨迹中的“过去观测 + 已执行动作 → 后续观测”仍可用来训练补偿器。困难不在于重新定义物理动力学，而在于局部历史的信息不足、部署输入分布变化和多步预测误差。

如果从最近收到的真实观测一路递推到当前，每个预测都会成为后续预测条件，长缺口下误差可能逐级放大。GLIDE 让 tokenizer 直接从可见观测和 mask 编出历史上下文，再仅生成最近 h 个位置。这是把旧历史的不确定性压进编码、减少显式递推深度，并不是恢复了所有真实历史。若 tokenizer 没保留足够的预测或决策信息，缩短窗口仍会损失性能（Appendix C.2）。

## 方法全貌与共同实验设置

收到的局部观测按生成时间放入历史，未收到位置使用 mask；共享参数但信息隔离的 causal tokenizer 生成每个时间位置的潜块。生成器读取这些历史潜块及对应前一动作，对最近窗口中缺失位置从高斯噪声开始做 K 次 endpoint 更新。更早缺失位置仍保留 tokenizer 编码。每次补完的块先在 signal=1 再前向读取特征；当前 agent-query 特征经 action head 得到局部 Q，使用当前合法动作集合取 greedy action。执行过的动作回写历史，网络参数在部署期间固定。

训练来自及时 replay：同一轨迹生成完整编码和合成 mask 编码，完整编码的 detached 副本给生成监督，原观测给重建监督，团队回报给 TD。训练用 QMIX mixer 读取全局状态，执行只保留本地编码、生成器与动作头，decoder 和 mixer 不参加动作选择（Fig. 3–4、Algorithm 1–2）。

### 实验设置

| 设置 | 内容 | 为什么重要 |
| --- | --- | --- |
| 任务 | SMAC：5m_vs_6m、MMM2、8m_vs_9m；MPE：主表写 MPE1/MPE2 | 三个离散合作战斗任务是主要量化证据，不能概括成广泛真实机器人验证 |
| 主指标 | SMAC win rate (%)；MPE team return | 胜率与回报不可混合求平均，MPE 负回报需按越大越好解释 |
| 主表训练/选择 | 四个独立种子，各 5M environment steps；按预算取最后 checkpoint，不按 delayed-test 选优；每条件 64 episodes | 避免把多 checkpoint 或多 episode 误当独立训练种子；RDC-ori 有配对例外，见下文 |
| 延迟 | 原始 Gaussian N(1,1)，先截负、ceil 整数化，再 cap=16；另测 fixed/uniform 与 raw mean/std sweep | 原始均值不等于实际包平均延迟、暴露观测 age 或历史缺失率 |
| 默认网络 | h=1，K=2；W=W_enc=16；3 层，宽 64、2 heads；latent=2×32 | 小步生成仍多次前向，不能直接推定运行耗时 |
| 优化 | AdamW，lr=4e−4；batch/micro-batch=16/16；γ=.99；grad norm=10；target 每 200 updates；探索退火 500k 步 | 可复现骨架较明确，GPU 型号、墙钟训练时间等尚未给出完整可核对表 |
| 输入 | 完整局部观测向量延迟，自身已执行动作与当前 legal mask 可用；mixer 可用及时 global state | “观测延迟”不等于任何实时信息都不可获得 |

记号先约定：bar z 是可见/mask 历史的编码，hat z 是生成潜块，tilde z 是二者按窗口规则组成的输入；h 是跨位置补全长度，K 是单块内部求解次数。完整定义在创新点三，就地涉及的符号在各公式后解释。

下文围绕三个核心创新展开；基础 QMIX 与重建监督作为支撑组件在相关创新内部解释，不将它们另行宣称为新增算法。各处公式保留原论文编号，附录实现细节优先于正文简写。

## 核心创新详解

### 创新点一：TTDE——从及时经验学习延迟执行能力

**核心主张与证据**：Sec. 3 将训练采集与执行的信息条件分离。机制上的关键不是假设部署延迟已知，而是复用及时数据中的动作条件转移关系；它属于问题设定贡献，不是一种新的优化器。先用公式界定信息权限，再用 Fig. 3 解释训练监督如何接入执行，最后用主实验检查这种协议下究竟保留多少协作能力。

#### Eq. 1–3：[[Timely Training and Delayed Execution|TTDE 信息约束]]

**要解决的问题**：分开环境物理定义、可接收历史与部署条件，避免把“训练不延迟”理解成“训练不遮蔽”。

$$
\begin{aligned}
\mathcal M&=\langle\mathcal S,\mathcal A,P,r,\Omega,O,N,\gamma\rangle,\\
\mathcal H^D_{i,t}&=(o^D_{i,\le t},a_{i,0:t-1}),\\
D^{\rm train}&=0,\quad D^{\rm exec}=D,\quad
\vartheta_t^{\rm exec}=\vartheta.
\end{aligned}
$$

- **符号与来源**：S/A/Ω 是状态/单 agent 动作/观测空间，P 是物理转移，r 团队奖励，O 观测映射；N 是 agent 数，γ 折扣。o^D 只含已收到且按生成时刻索引的观测。
- **逐项作用**：D 是部署的未知延迟分布；参数固定约束排除执行端在线适配，动作历史仍始终可用。
- **接到哪里**：Eq. 4 比较同一策略在及时和延迟信息下的回报；Eq. 19 用 mask 表示缺失。
- **适用边界**：当前合法动作集合是额外条件，Eq. 24 明确补出；时间戳与有界延迟属于实现假设。

#### Figure 3：及时训练如何迁移到延迟执行

![[assets/GLIDE/GLIDE_fig03.png]]

确认补偿器从哪里学到当前观测预测，以及推理输入是否偷用了未来或及时真值。 上半部 Env 行按物理生成时刻排列；灰色场景尚未到达，橙色框是条件生成，蓝色箭头给可用历史，绿色策略消费估计。下半部 Training Step 使用及时片段监督后续观测；虚线连接训练出的相同参数。

在示例时刻 t 可见的最新包是 o(t−2)，但自身 a(t−2)、a(t−1) 已知；补偿沿已执行动作推到当前，而不是搜索尚未执行的候选动作。训练的目标来自真实及时片段，执行端没有相同真值接口。 解释 Sec. 3 的 TTDE 与 Eq. 7–11 的动作条件预测为何能连接；也说明这不是部署阶段在线再训练。

画中的分布只是示意，不能证明校准性。后续实际 h=1 的版本不必显式生成图中每个中间缺失时刻，旧历史交由 masked tokenizer；另有当前合法动作 mask 的实时信息假设。

机制上，未收到的观测不能直接进入策略，因此比较的是同一动作规则在不同可用历史下的行为。接下来的回报恒等式说明：只有那些改变了动作分配、并且被参考动作价值加权的输入差异才影响回报；不是所有重建误差都同等重要。

#### Eq. 4–5：回报差与策略不一致

**要解决的问题**：定位延迟怎样改变已学策略的动作，从而改变团队回报，而不是把任何预测误差都直接等同于性能下降。

$$
\begin{aligned}
\Delta J_D(\boldsymbol\pi)
&=J_0(\boldsymbol\pi)-J_D(\boldsymbol\pi)\\
&=\mathbb E_D\!\left[\sum_{t=0}^{T-1}\gamma^t
\sum_{\mathbf a\in\mathcal A^N}
\big(\boldsymbol\pi(\mathbf a\mid H_t^0)
-\boldsymbol\pi(\mathbf a\mid H_t^D)\big)
Q_t^0(s_t,H_t^0,\mathbf a)\right],\\
\varepsilon^D_{i,t}
&=\tfrac12\sum_{a_i\in\mathcal A}
\left|\pi_i(a_i\mid\mathcal H^D_{i,t})
-\pi_i(a_i\mid\mathcal H^0_{i,t})\right|.
\end{aligned}
$$

- **符号与来源**：H 是各 agent 历史组成的 joint history；两个历史沿同一条 delayed trajectory、共享过去实际动作。Q^0 是在该状态和完整历史下先执行给定动作、之后用及时信息继续的参考价值。
- **逐项作用**：动作概率差必须乘及时 Q 才决定回报差方向；转移核相同使 Appendix A 可以用 Bellman 递推与望远镜求和得到等式。
- **接到哪里**：Eq. 18/46 约束潜输入误差造成的不一致，但没有取消 Q 权重，也没保证每一次减少不一致都提高 return。
- **适用边界**：有限 horizon、可积奖励、固定策略及条件独立私有随机性；不是分别运行两个环境后在不同状态上直接相减。TV 衡量完整动作分布，和 greedy agreement 不同。

#### Table 1：主表支持什么、不支持什么

下面提取与核心论点相关的 QMIX、及时训练 RDC、GLIDE-0/1.2。表内是四种子均值±样本标准差；原表其余 MAIC、CoDe、VIL2C、RDC-ori 行未逐项转录，覆盖情况在文末登记。

| 方法 | 5m_vs_6m 无延迟 | 延迟 N(1,1) | MMM2 无延迟 | 延迟 N(1,1) | 8m_vs_9m 无延迟 | 延迟 N(1,1) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| QMIX | 68.4±3.5 | 0.0±0.0 | 93.8±0.0 | 10.2±3.3 | 96.1±3.9 | 1.2±2.3 |
| RDC（及时训练适配） | 71.5±12.6 | 0.0±0.0 | 81.2±20.7 | 9.4±6.1 | 59.0±34.4 | 4.7±3.1 |
| GLIDE-0 | 56.2±13.3 | 8.6±5.5 | 48.4±10.1 | 21.1±7.0 | 86.3±4.8 | 19.5±6.9 |
| GLIDE-1.2 | 49.5±30.0 | 22.9±20.8 | 72.7±21.1 | 49.2±29.8 | 82.0±3.3 | 28.9±5.5 |

延迟下 GLIDE-1.2 相对 GLIDE-0 的绝对均值增加为 14.3、28.1、9.4 个百分点，支持生成步骤的作用。可是 5m_vs_6m 的 22.9±20.8 和 MMM2 的 49.2±29.8 波动很大，不能仅凭均值断言稳定显著领先。无延迟时 GLIDE 的三项平均胜率均低于 QMIX；这说明训练/表示改变并非免费保留原始 timely performance，而不是说补偿不能改善部署表现。

| 方法 | MPE1 无延迟 | MPE1 延迟 | MPE2 无延迟 | MPE2 延迟 |
| --- | ---: | ---: | ---: | ---: |
| QMIX | −28.7±10.1 | 36.3±11.2 | 262.0±78.0 | 146.5±64.3 |
| MAIC | −26.1±9.7 | −36.3±10.5 | 469.1±130.3 | 136.4±70.0 |
| GLIDE-0 | −31.0±0.3 | −39.5±2.3 | 281.55±7.7 | 133.8±9.6 |
| GLIDE-1.2 | −27.6±0.4 | −36.5±0.9 | 414.9±15.2 | 159.9±4.2 |

MPE1 的 delayed QMIX=+36.3，GLIDE=−36.5，按原文数值不能说 GLIDE 最好；也不能未经原始记录就自行把 +36.3 改成负号。MPE2 delayed 的 GLIDE=159.9 略低于原表 VIL2C=160.3±69.5；GLIDE 误差较小但“全部任务最优”仍不成立。Sec. 5.1 的 MPE 两个 scenario 名仍为“–”，Appendix D.2 只说明 simple_spread_v3，无法可靠把 MPE1/MPE2 逐一对应到不同具体配置。这是稿件中的可核实信息缺口。

RDC-ori 不满足与及时训练基线完全相同的训练协议，且脚注标明保留及时自身信息。Appendix E.1.3 又说其既有 delayed entries 与 no-delay entries 不构成 matched checkpoint pairs。因此既不能把它当严格 TTDE 同条件 baseline，也不能用原表 no-delay→delay 差值估计其单 checkpoint 的损失。

主表给出主要任务结果。延迟网格和跨分布测试也显示相对收益，但较长缺口仍明显退化；这些是有限测试条件下的经验结果，不是任意未知延迟下的保证。这里不再展开重复的鲁棒性曲线。

**边界与判断**：TTDE 的实际协议成立，但“及时采集”不意味着更新时从不见缺失输入。当前 legal mask、时间戳与 cap 是额外假设；上面结果也显示长期缺失仍会退化。MPE 的例外及不同统计口径限制了“普遍有效”的表述。

### 创新点二：动作条件潜空间生成——把缺失输入接回合作决策

**核心主张与证据**：Sec. 4.1 的机制是从局部历史与已执行动作生成当前观测的潜表示，再让同一合作动作规则消费它；新意在这种执行补偿接口及其训练组合，不在重新发明 flow matching。下面按“条件生成 → 公式中的有限步求解 → 架构中的输出去向 → 训练监督 → 配对验证”展开。

#### [[Generative Latent Delay Compensation|动作条件潜空间生成器]]

- **证据锚点**：Sec. 4.1；Eq. 7–16、37–41；Appendix B.1–B.2；Fig. 4、Table 3–4。
- **要解决的子问题**：tokenizer 编出的缺失位置只是历史条件下的确定表示，未必等同于当前真值的完整编码。生成器显式拟合“历史 + 自身动作 → 当前潜块”的条件分布，为当前决策补上可预测但未到达的信息；GLIDE-0 保留特征网络而禁用采样，可检验这个额外步骤的贡献。
- **输入与时间语义**：目标位置 u 的输入包括其前置历史潜块、每位置前一条已执行的 one-hot action、signal level α、当前混噪潜块，以及 learned agent query。当前目标只能使用 a(u−1)，不能消费即将选择的 a(u)。初始动作和空历史为零向量；每个目标的 W 窗口随目标自身移动，不能把当前决策窗左边界套给全部目标。
- **机制**：先从标准高斯采样与 2×32 潜块同形状的噪声。endpoint predictor F 在固定历史条件 c 下，读取混噪 latent 与 α，估计干净终点。采样器用 Eq. 13 做 K 次更新，每次把当前向量朝预测终点推进；到 signal=1 后额外前向，读取 agent-query 决策特征。若 h>1，按旧到新依次生成，早期完成块成为后期条件。生成器与 tokenizer 是不同 Transformer，三层、宽 64、两头的配置保持本地信息隔离。
- **输出与连接**：输出当前缺失的潜块 hat z，不直接输出动作或奖励。完成 latent 与历史共同进入同一个 generator Transformer 的 feature readout，再由 action head 给 Q。输出解码为观测只用于训练监督，不是执行时先解码再编码的必经步骤。
- **训练与推理**：F 用随机 α 的 endpoint MSE 学干净潜块；sample MSE 约束有限 K 步真正采出的结果；generated-reconstruction 通过 decoder 约束观测内容；当前生成块也接受 TD 梯度。历史编码和先前生成块 detach，避免贯穿整个 completion 链的反传。推理保留 F 与特征网络，使用固定参数；原实现按位置保存噪声，新包改变上下文后可复用该位置噪声，不能误写成每次决策全部重抽。
- **假设与失效边界**：只以自身动作和局部历史建模，队友/敌人的隐状态使真实条件分布仍可能多峰。endpoint MSE 与对随机生成结果的 MSE 都可能鼓励均值预测，论文没有给出严格的多峰覆盖或概率校准检验。K=2 只是算力选择，不能把它自动视为精确 ODE 解，也没有证明 conditional flow 是收益所必需的模型家族。

#### Eq. 13–14、41：[[Flow Matching|终点参数化条件流与少步采样]]

**要解决的问题**：从噪声产生当前潜块，并在 K 很小时直接训练真正用于决策的样本。

$$
\begin{aligned}
z_\alpha&=(1-\alpha)z^{\rm noise}+\alpha z,
\quad\alpha\sim\mathcal U(0,1),\\
z^{(0)}&=z^{\rm noise}\sim\mathcal N(0,I),\\
z^{(j+1)}&=z^{(j)}+
\frac{F(z^{(j)},j/K,c)-z^{(j)}}{K-j},
\quad j=0,\ldots,K-1,\\
\hat z&=z^{(K)}.
\end{aligned}
$$

- **符号与来源**：z 是训练目标干净潜块，α 是插值信号，F 预测干净终点而非直接回归 velocity，c 为固定动作条件历史。采样噪声与训练 endpoint 插值噪声按 Appendix B.1 的独立采样规则处理。
- **逐项作用**：相应流场为 v=(F−z_α)/(1−α)，对 α_j=j/K 用步长 1/K 的左 Euler 得到分母 K−j；最后 j=K−1 的更新直接返回最后网格点的 F 输出，不会除以零。
- **接到哪里**：K 次 refinement 后要再在 signal=1 前向读取当前决策特征，故计算次数不是只有 K。hat z 进入 sample/generated reconstruction 和局部 Q。
- **适用边界**：有限步采样定义了实际 q_θ，不是精确连续流；GLIDE-0 是绕开 sampler，不是将 K=0 填进分母。endpoint 损失也不是原始 velocity MSE 的无权重数值等价写法，不能把本文目标直接说成标准速度损失。

#### Figure 4：历史编码、有限补全与动作头

![[assets/GLIDE/GLIDE_fig04.png]]

区分 tokenizer 编码、真正生成的潜块及最终决策特征，避免把三个网络混成一个预测器。 左侧本地观测/mask 经 tokenizer 得到蓝色历史编码；近期橙色位置用生成结果覆盖；中央 causal transformer 读取完成历史；右侧演示 h=2、K=3 的两个目标各做三步更新，绿色 action head 消费当前特征。

t−3 缺失但较旧，保留 masked-history encoding；t−1 和 t 为近期缺失，先补 t−1 再将其接入 t 的条件。每个位置内部的三次 refinement 与跨位置的两级 completion 是两种不同的循环。 把 Eq. 19–20 的有限窗口和 Eq. 13 的单块采样接在一起，解释短窗口为什么能减少串行生成深度；Appendix Fig. 12 是这一架构的重复细化说明。

图示的 h=2、K=3 不是默认 h=1、K=2；场景图片只是缺失观测的示意，不意味着 SMAC 输入是视觉像素。默认输入为环境观测向量，latent block 是 2×32，不是整张生成图像。

Fig. 4 中绿色动作头实际消费的是 generator 的 agent-query 特征，不是解码出的观测。为看清生成结果怎样得到团队回报的训练信号，需要把局部 feature 与集中训练 mixer 的接口接起来。

#### [[QMIX|合作动作价值学习与决策特征]]

- **证据锚点**：Eq. 11、17、33–35；Appendix B.1–B.2；Table 2、4–5。
- **要解决的子问题**：补出 latent 只是恢复输入，团队仍需学习如何把局部决策组合成高回报联合行为。QMIX 用 state-conditioned 单调 mixer 训练全局值，局部动作头保持分散选动作；它不是让一个集中 actor 在执行时读取所有补偿结果。
- **输入与时间语义**：本地 feature b(i,t) 来自 generator 的 agent-query，宽 64；局部 head 对当前合法动作计算 Q_i。训练 mixer 额外读取及时全局 s_t 和各 agent 的局部值，下一时刻 target 使用 done mask。该全局状态只在训练出现，当前合法动作信号则训练和执行均可用。
- **机制**：先用 signal=1 的当前 completed block 与历史读出 b，再由 layer norm 和两层 MLP 生成动作值。执行在合法集合取 argmax；训练交互加 epsilon-greedy 探索。TD 中 online local values 选下一合法动作，target 网络评估总值，online/target 两支使用相同 masks 和 completion noise，防止两支随机输入不匹配扩大 target 噪声。
- **输出与连接**：得到局部动作和联合 TD 目标。随机生成 latent 即使后接 greedy head，边缘化噪声后也可能诱导一个动作分布，Eq. 33 正式定义这一点；诊断图的 softmax(Q) 不是这个分布。GLIDE-0 仍保留相同的 feature readout 网络，只去掉采样和生成损失，避免把“无生成”误读成回到普通 QMIX 网络。
- **训练与推理**：TD 更新局部决策网络、在线 mixer 及当前生成表示的可导路径；target 分支无梯度，200 次 learner update 后 hard update。推理去掉 mixer、target branch 和优化器，仅本地计算 feature/Q 并固定参数执行。VDN 实验只替换 mixer，检验接口可迁移性，不能外推到任意 actor-critic 或连续动作 learner。
- **假设与失效边界**：QMIX 的单调分解约束仍在，补偿器不解决所有合作信用分配困难。若 Q 的前两动作 margin 极小，微小 latent 误差也会翻转 greedy action；因而不能直接对 greedy policy 套概率 Lipschitz 假设，更不能用 latent MSE 下降单独推导胜率必涨。

#### Eq. 17、33–35：TD 与随机生成诱导的动作分布

**要解决的问题**：用团队回报训练局部 feature，并说明 greedy head 为何仍能在边缘化后产生随机动作分布。

$$
\begin{aligned}
\pi_i(a\mid H)
&=\mathbb E_{Z\sim q_\theta(\cdot\mid H)}
\left[1\!\left\{a=\arg\max_{a'\in\mathcal A^{\rm legal}_{i,t}}
Q_i(b(Z,H),a')\right\}\right],\\
\mathcal L_{\rm MARL}
&=\mathbb E[(Q_{\rm tot}(s_t,\mathbf b_t,\mathbf a_t)-y_t)^2],\\
y_t&=r_t+\gamma(1-\mathrm{done}_t)
Q^{\rm tgt}_{\rm tot}(s_{t+1},\mathbf b^{\rm tgt}_{t+1},\mathbf a^*).
\end{aligned}
$$

- **符号与来源**：Z 为当前决策生成块的集合，固定 tie-break 定义 argmax；b 是 generator agent-query 特征；a* 由 online local Q 在合法动作中选取，target 网络评估。
- **逐项作用**：done 关掉终止后的 bootstrapping；同样的 mask/noise 供 online 与 target 使用。动作分布来自 latent sampling，而不是对 Q 做 softmax 后按该分布选。
- **接到哪里**：TD 梯度传入当前 generated block；Eq. 5 的 TV 理论比较的是这种概率值策略或满足其敏感性假设的动作规则，实际 greedy agreement 用另一条 margin 论证。
- **适用边界**：softmax(Q) 图像只用于诊断偏好；其温度也能改变外观，不能当成 Eq. 33 的经验估计。

生成块必须既服务控制，也保留观测语义；下面的 decoder 和损失是这一补偿机制的训练支撑，而不是另一个独立创新。特别区分端点预测、实际 K 步样本、原观测重建和 TD，才能理解停止梯度的位置。

#### 观测重建监督与梯度隔离

- **证据锚点**：Eq. 12、15–16、21–22、36–39；Table 3；Algorithm 1。
- **要解决的子问题**：仅用 TD 学表示可能忽略对补偿重要但尚未影响即时回报的信息；仅让 latent target 随生成器一起变化又可能把匹配损失降下来却没有学到有用预测。decoder 提供原观测空间监督，detached targets 和上下文规定哪些网络被每个目标训练。
- **输入与时间语义**：及时 replay 中每个有效 agent-time 位置都保留真实 o；完整和 mask history 各自产生一个 latent，缺失当前块集合 V_miss 另提供生成监督。padding、终止后的转移不参与损失。生成重建的 c_dec 由前面的 masked encodings 构成固定历史，与包含先前生成块的 c_gen 不同。
- **机制**：观测 decoder 把 32 维 latent tokens 投影回宽 64，加一个 observation query，经独立 Transformer 后线性读出 D_o 维重建。完整与掩码重建的坐标 MSE 平均训练 encoder/decoder；endpoint 与 sample 目标都用 sg(z_full)。生成观测重建让当前 hat z 通过 decoder 接收监督，但 decoder 历史缓存 detach；不能把固定 c_dec 偷换成随生成递推的历史。
- **输出与连接**：训练得到内容保真的表示和四类辅助信号，再与团队 TD 加权求和；decoder 输出的观测向量用于算损失，不作为 actor 必需输入。V_miss 为空时生成辅助项为零，避免错误除以空集合。
- **训练与推理**：Table 3 明确当前生成块收到 TD、sample、generated-reconstruction 梯度；endpoint 路径训练 F；完整/掩码重建训练 encoder/decoder；历史条件、标签和 target TD 分支停梯度。稿件未逐参数列出每项 decoder loss 是否更新所有 decoder 权重的完整矩阵，不应补造冻结规则。推理删去损失及 decoder，保留已经学到的潜空间接口。
- **假设与失效边界**：重建误差小不等价于对决策最重要的变量恢复正确，也不保证部署历史分布上的误差小。随机 mask 训练仍改变更新输入分布，所以应评估 mask 模式的匹配程度；它没有使用真实延迟 rollout，但并不消除分布外问题。

#### Eq. 12、15–16、21–22、36–39：联合目标与监督位置

**要解决的问题**：同时学可重建的历史编码、可用的有限步补偿，以及团队动作价值。正文采用概括记号，附录明确位置平均和 stop-gradient。

$$
\begin{aligned}
z^*&=\operatorname{sg}(z^{\rm full}),\\
\mathcal L_{\rm rec}
&=\frac1{2|\mathcal V|}\sum_{(i,t)\in\mathcal V}
\big[\operatorname{mse}(D_\omega(z^{\rm full})_{i,t},o_{i,t})
+\operatorname{mse}(D_\omega(\bar z)_{i,t},o_{i,t})\big],\\
\mathcal L_{\rm end}
&=\mathbb E_{(i,t)\in\mathcal V_{\rm miss},\alpha,z^{\rm noise}}
\operatorname{mse}(F(z_\alpha,\alpha,c^{\rm gen}_{i,t}),z^*_{i,t}),\\
\mathcal L_{\rm sample}
&=\mathbb E_{(i,t)\in\mathcal V_{\rm miss},z^{\rm noise}}
\operatorname{mse}(\hat z_{i,t},z^*_{i,t}),\\
\mathcal L_{\rm grec}
&=\mathbb E_{(i,t)\in\mathcal V_{\rm miss},z^{\rm noise}}
\operatorname{mse}(D_\omega(\hat z_{i,t};c^{\rm dec}_{i,t}),o_{i,t}),\\
\mathcal L
&=\mathcal L_{\rm MARL}+\lambda_{\rm rec}\mathcal L_{\rm rec}
+\lambda_{\rm gen}(\mathcal L_{\rm end}+\mathcal L_{\rm sample})
+\lambda_{\rm grec}\mathcal L_{\rm grec}.
\end{aligned}
$$

- **符号与来源**：V 为有效 agent-time，V_miss 为需要监督的缺失当前块；mse 在各坐标上平均，sg 停止 encoder target 的梯度。正文 Eq. 22 写 masked reconstruction，附录实际实现 Eq. 36 同时平均完整与 masked 两支，不应漏掉完整重建。
- **逐项作用**：rec 保留观测内容；end 学任意插值层级的终点；sample 直接约束有限求解器；grec 保证生成潜块能解释观测；MARL 提供决策相关监督。默认启用的各权重为 1。
- **接到哪里**：Table 3 控制参数更新路径；Algorithm 1 是把这些项接成一次优化的具体顺序。V_miss 为空时生成项为零。
- **适用边界**：这些 MSE 是及时 replay + 合成 mask 上的训练目标，理论右侧却是匹配部署历史上的误差，二者不能无条件视为相等。没有单独所有 loss 的完全消融，不能逐项宣称必要性已证。

- **Table 3 / 梯度**：target z*、generator history、decoder history、target TD 分支 detach；当前 hat z 接 TD/sample/generated reconstruction，完整/masked reconstruction 训练 encoder/decoder。它决定了实现，不能只看总损失假设所有梯度贯穿历史。

- **Table 4 / 网络**：tokenizer：D_o→64，2 learned latent，64→32+tanh；generator：前一动作、signal、2 latent、agent query；feature MLP 64→64→64；Q head 64→64→|A|；decoder：32→64 latent+observation query，输出 D_o。详见方法模块；未省略核心维度。

训练目标降低的是潜输入误差，但实际动作是 argmax。下面的 margin 公式解释这种输入改进什么时候能保留决策，再用同权重、同轨迹的影子分支检验，而不是仅比较两个独立训练模型。

#### Eq. 18、42–49：误差、不一致与 greedy margin

**要解决的问题**：把补偿精度接到决策差异，同时处理 argmax 不连续这一实际问题。

$$
\begin{aligned}
e_{i,t}^2&=\sum_{k=0}^{t}
\|\tilde z_{i,t-k}-z^0_{i,t-k}\|_2^2,\\
\varepsilon^{\rm comp}_{i,t}
&\le L_i\sqrt{\mathbb E[e_{i,t}^2]},\\
m_{i,t}&=Q_i(c^0_{i,t},z^0_{i,t},a^0)
-\max_{a\ne a^0}Q_i(c^0_{i,t},z^0_{i,t},a),\\
\max_a|Q_i(c_{i,t},\tilde z_{i,t},a)
-Q_i(c^0_{i,t},z^0_{i,t},a)|&\le L_{Q,i}e_{i,t},\\
\Pr(a^{\rm comp}\ne a^0)
&\le\Pr(m_{i,t}\le\eta)
+\frac{4L_{Q,i}^2}{\eta^2}\mathbb E[e_{i,t}^2],\quad\eta>0.
\end{aligned}
$$

- **符号与来源**：z^0 为同权重 encoder 在完整及时历史下的参考，输入历史与过去执行动作保持配对；有限 context 时只累加真正使用的 latent。L_i 来自 Eq. 45 的 TV 输入敏感性假设，L_Q 来自 Eq. 48 的 Q 误差条件。
- **逐项作用**：TV 凸性加 Cauchy–Schwarz 得 Eq. 46；greedy 分支中，当 m>2L_Q e 时最优动作不翻转，再对误差平方用 Markov 不等式得 Eq. 49。小 margin/并列最优占比由第一项保留，不能被 MSE 单独控制。
- **接到哪里**：Fig. 8(b) 测当前潜块误差，Fig. 8(a)/9 测动作一致，Eq. 4 再说明动作改变对回报的权重。
- **适用边界**：当前块 MSE 不等于整段 e²；L_i/L_Q 未被实验估计为统一常数，训练损失也不直接给部署误差保证。局部输入稳定性不等于对任意 dynamics shift 或无界延迟的鲁棒性。

#### Eq. 23、63–64：用配对诊断检验补偿机制

**要解决的问题**：在相同权重、轨迹、过去动作和合法动作集下，检验输入估计是否更接近及时参考，以及动作是否更一致。

$$
\begin{aligned}
\operatorname{Agree}^{\ell}
&=\frac1{|\mathcal E|}\sum_{(e,t,i)\in\mathcal E}
1\{a^\ell_{i,t,e}=a^0_{i,t,e}\},\\
\operatorname{MSE}
&=\frac1{|\mathcal E|}\sum_{(e,t,i)\in\mathcal E}
\frac{\|\tilde z_{i,t,e}-z^0_{i,t,e}\|_2^2}{LD_z}.
\end{aligned}
$$

- **符号与来源**：E 只含当前观测缺失且合法动作数>1 的决策；e 是 episode 编号，避免与输入误差 e 混读。默认潜块坐标数 LD_z=64，timely shadow 的参考编码为 z^0。
- **逐项作用**：Agree 按 eligible decision 汇总，不是每 agent 或每 episode 等权平均；MSE 为当前块坐标平均，不等于理论中整个 context 的输入误差。tokenizer-only 路径将 tilde z 替换成 bar z。
- **接到哪里**：直接用下面 Fig. 8–9 检验当前生成是否改善输入并恢复动作；bootstrap 与 episode/seed 统计单位必须分别解释。
- **适用边界**：没有 eligible decision 时不报分数；动作一致不代表必然提高回报，softmax(Q) 也不是 Eq. 33 的动作分布。

#### Figure 8：同权重生成开关与潜表示误差

![[assets/GLIDE/GLIDE_fig08.png]]

检验生成本身是否让同一个策略更接近它的及时决策，而不是将不同模型学得不同好坏混在一起。 (a) 比较生成开启、同一 GLIDE 权重关闭生成、独立 GLIDE-0 的 greedy agreement；横轴 Gaussian mean，纵轴与 timely shadow 的动作一致率。(b) 比较 tokenizer 当前编码与生成当前 latent 对 timely reference 的 episode-level MSE。

生成开启在所测 mean=1、2、4、6、8 都比同权重关闭生成更一致；MSE 箱线图中 generated latent 的中位数和主体分布明显低于 tokenizer。两个观察分别定位到决策变化和输入表示，而不是仅比较最终胜率。 为“补偿减少输入误差并恢复及时行为”提供直接配对诊断，是 Eq. 18/49 的经验对应。

(a) 是一个 saved-best checkpoint，bootstrap 按整 episode 重采样，95% CI 不是跨种子置信区间；(b) 是四个独立模型各 128 episodes，总计每箱 512 个 episode MSE，不能称 512 个独立训练种子。这里测当前块误差，不能等同于理论全 context 的 e²。

- **Table 2 / VDN**：8m_vs_9m，VDN 的无延迟 49.5±3.2、延迟 5.4±3.5；VDN+GLIDE 对应 64.4±3.6、54.3±12.4。支持兼容第二种 value decomposition learner，但只在一个任务上验证，不能推导 actor-critic/连续动作通用性。Conclusion 仍说验证使用 QMIX backbone，与新增 VDN 证据的文字更新不完全一致。

正文 Sec. 5.4 还报告同权重补偿后动作一致率由 67.89% 升至 79.62%（增加 11.73 个百分点）。该结果与 Fig. 8 的诊断一致；归一化 Q profile 不是 Eq. 33 的动作采样分布，不能据其外观计算策略 TV。

**边界与判断**：配对开关证据支持生成改善当前表示与动作一致性，但没有相同算力的 deterministic/Gaussian predictor 或其他生成模型对照，不能单独归因于 flow 家族。latent MSE、greedy agreement、完整策略 TV 与最终回报是不同对象；多峰分布保真与端到端耗时未被验证。

### 创新点三：掩码因果历史与短窗口——少生成旧状态仍保留决策信息

**核心主张与证据**：Sec. 4.2 让 masked causal tokenizer 承担旧历史，只对最近 h 个未到位置显式生成。机制上的取舍是用历史编码减少递推深度；它不是删掉旧信息，也不是声称 h=1 永远无损。先解释编码及时间窗，再用 Fig. 10–11 检验历史编码、h/K 和遮蔽训练的作用。

#### [[Masked Causal Tokenizer|掩码因果历史编码器]]

- **证据锚点**：Sec. 4.2；Eq. 19–21、36、40；Appendix B.2、C.1；Table 4。
- **要解决的子问题**：单帧编码不能代表缺失位置之前的可用历史；从最后真实观测起逐步生成又会产生长预测链。该模块让每个历史位置即使当前输入被遮蔽，也可读更早可见信息，给生成器提供无需逐帧幻觉补全的上下文。移除时间编码会切断这条压缩历史的路径，但生成器自己的历史 attention 仍可保留，消融不能混淆两者。
- **输入与时间语义**：对决策时刻 t，位置 u≤t 输入其已暴露的观测投影，否则输入可学习 e_mask。实际 mask 替换在线性投影后的 embedding 上，而不是把任意长度的原始向量换成同一维变量；Eq. 19 是简写。编码器对每个 agent 单独读序列，W_enc=16 是直接可访问时间窗；参数共享不等于私有输入共享。
- **机制**：先把 D_o 维观测投影到 64，附加两个可学习 latent tokens。两层 within-step attention 让 latent 查询本步观测/latent，随后一层 temporal attention 在相同 token 位置上因果聚合，时间位置使用 rotary embeddings。每个 latent 输出经 64→32 线性与 tanh，形成 L=2、D_z=32 的潜块。完整与 mask 序列走同一套 encoder；晚到包更新后重编码受影响的因果后缀。
- **输出与连接**：masked encoding 记作 bar z，complete-history encoding 记作 z_full；它们不相等，即使当前位置收到观测，也可能因更早历史缺失而不同。bar z 用作旧历史和未生成位置的输入；z_full 的 detached 副本给 endpoint/sample 标签；重建 decoder 消费完整和 mask 两支。
- **训练与推理**：L_rec 的完整及掩码重建分支训练 encoder/decoder；预测标签 sg(z_full) 不允许 latent loss 追着 encoder 改标签。推理保留 encoder 与缓存，删除训练用 decoder；因果编码随新包到达刷新，不执行参数更新。合成 mask 概率按 agent/sequence 先抽 p_i，再独立遮蔽位置，而不是全库统一固定比例。
- **假设与失效边界**：需要时间戳和有限延迟上限来提交不会再改变的前缀；观察缺口中不可推断的事件不能被编码器凭空恢复。W_enc 只约束直接 attention，层叠或缓存可能包含更早信息，不能简单宣称所有有效历史严格只有 16 步。遮蔽训练若与执行的突发缺失模式相差很大，重建质量可能下降。

#### Eq. 6–11、19–20、50–54：编码、上下文与实际补全

**要解决的问题**：明确一个时间位置何时用收到编码、何时生成、何时仅用 mask history。

$$
\begin{aligned}
z_{i,u}&=E_\phi(o_{i,u}) &&\text{(单帧版本，Eq. 6)},\\
\bar z_{i,u}&=E_\phi(\bar o_{i,0:u}),\quad
\bar o_{i,\ell}=\begin{cases}
o_{i,\ell},&1_t^{\rm rec}(o_{i,\ell})=1,\\
e_{\rm mask},&1_t^{\rm rec}(o_{i,\ell})=0,
\end{cases}\\
\tilde z_{i,t-k}&=\begin{cases}
\bar z_{i,t-k},&1_t^{\rm rec}=1,\\
\hat z_{i,t-k},&1_t^{\rm rec}=0,\ k<h,\\
\bar z_{i,t-k},&1_t^{\rm rec}=0,\ k\ge h,
\end{cases}\\
\hat z_{i,u}&\sim q_\theta(\cdot\mid c_{i,u}),\quad
a_{i,t}\sim\pi_i(\cdot\mid c_{i,t},\tilde z_{i,t}).
\end{aligned}
$$

上式第三行是有限 h≥0 的 Eq. 20；rec 指对应目标包的到达指示，不是一个对所有位置相同的标量。完整窗口定义如下，覆盖 h=−1：

$$
\begin{aligned}
\mathcal T_t&=\{\max(0,t-W+1),\ldots,t\},\\
\mathcal T_t^{(h)}&=\begin{cases}
\varnothing,&h=0,\\
\{t-k\in\mathcal T_t:0\le k<h\},&h>0,\\
\mathcal T_t,&h=-1,
\end{cases}\\
1^{\rm gen}_{t,h}(o_{i,u})
&=1\{u\in\mathcal T_t^{(h)}\}(1-1_t^{\rm rec}(o_{i,u})),\\
\mathcal T^{\rm ctx}_u
&=\{u-\ell:1\le\ell\le\min(u,W-1)\},\\
c^{\rm gen}_{i,u}
&=(\tilde Z_{i,\mathcal T^{\rm ctx}_u},
a_{i,\max(0,u-W):u-1}),\\
c^{\rm dec}_{i,u}&=\bar Z_{i,\mathcal T^{\rm ctx}_u}.
\end{aligned}
$$

- **符号与来源**：bar o 的 mask 写法代表实际 projected embedding 替换；tilde Z 是编码或生成拼成的历史，hat z 为采样，bar z 为 tokenizer 输出。u=t−k 是目标时刻，c_init 使用零 latent/action。
- **逐项作用**：h 控制生成目标，W 控制目标各自的直接历史输入，W_enc 控制 tokenizer；generator context 可含先前生成，decoder context 不含这一替换。
- **接到哪里**：生成条件送 Eq. 13；最后 signal=1 特征读出送动作头，decoder context 仅送 Eq. 39。
- **适用边界**：received 位置的 bar z 仍可能因更早 mask 与完整历史编码不同；只有单帧直接编码时收到位置误差严格为零。不能把 Eq. 8 的单帧解释直接套到完整 causal tokenizer。

#### 有限补全窗口与到达缓存

- **证据锚点**：Eq. 20、50–54、65；Appendix C.1；Algorithm 2；Table 6。
- **要解决的子问题**：全历史生成会在真实时间步之间形成串行依赖；到达顺序又可能与生成顺序不一致。该模块规定到底补哪些位置、如何更新被迟到信息影响的历史，以及何时可以保留不变缓存。没有这些定义，“短窗口”既无法复现也可能读取错误时间信息。
- **输入与时间语义**：时刻 t 的候选目标为最近 W 个位置；h 只选择其中最近 h 个。h=0 完全不采样，h=−1 表示候选窗 full completion；三者都不是把全 episode 无限生成。收到包带生成时间戳，包装器只暴露 freshest arrived packet；控制器还保留此前真正暴露过的观测。
- **机制**：先把新包插回原时间位置，刷新该位置后受影响的因果编码，并保留早于 t−d_max 的 committed prefix。再按 Eq. 50–52 标记“窗口内且未收到”的目标，旧目标先补、新目标后补。每个目标各有最多 W−1 个前置 latent 输入及边界前一动作；例如 t=30、W=16、h=4 时首目标 27 能直接读 12…26，而不是仅能读当前候选窗 15…30。最后保留 received-history 编码与逐位置噪声，动作完成后释放 generated context。
- **输出与连接**：得到 tilde z 完成序列；窗外缺失位置也有 bar z，绝不是被删除或已恢复为真值。该序列同时决定当前生成条件和动作特征。若某生成层所有目标均已收到，可以跳过 K 次 solver，但仍需 signal=1 特征读取。
- **训练与推理**：训练用同样窗口规则构造 masked replay 条件，但梯度不穿过前级完成块；推理用真实到达历史及固定权重。h 控制跨时间位置生成深度，K 控制单块内求解深度，W 与 W_enc 分别控制 generator 和 tokenizer 的直接注意范围。四个量不能互换。
- **假设与失效边界**：需要可用时间戳、已知有界延迟与缓存范围，不能直接覆盖无界迟到、完全无时间戳或动作延迟系统。h 越大不一定越好，full 在 Fig. 10(c) 低于 h=4；缩短生成链可能减少误差，但也可能损失旧隐状态信息，这取决于编码是否充分。

上式中窗外缺失位置仍有 bar z，窗口内预测也使用各自前置动作。这使“只生成当前块”与“只读当前输入”完全不同；对应的消融必须分开改变 W_enc、h 与 K，而不能一起减少后把收益归给单个组件。

#### Figure 10：h、K 与历史编码的三个问题

![[assets/GLIDE/GLIDE_fig10.png]]

分别验证 tokenizer 的时间上下文、单块 solver refinement 和跨块 completion horizon，避免把所有改动都笼统叫“生成更多步”。 (a) history/tokenizer per-step 对照；(b) h=1 时 K=1/2/4；(c) K=2 时 h=1/2/4/full；纵轴均为 8m_vs_9m 延迟胜率。

(a) GLIDE-0 history 18.0%，GLIDE-1 history 25.6%，per-step 19.5%，但误差条较大。(b) K 增加时标注 24.22%、35.94%、40.62%；(c) h 增加为 35.94%、41.41%、46.88%、full 42.19%，并非越长越优。 支持“历史编码 + 显式生成”组合与计算/精度取舍；full 低于 h=4 与累计误差解释相容，但本图没有直接测每一预测深度的误差传播，所以不能独占这一因果解释。

(a) 是每配置四独立种子、约 5M checkpoint、每个 128 episodes、cap=8；(b)(c) 未同等明确报告完整种子/方差，不能把柱形间距直接称显著。图中 GLIDE-1 简写与默认 GLIDE-1.2、横轴“generation/window”的文字需按 h/K 定义解析，不可与主表数值强行混合。

- **Table 6 / 消融控制**：mask 内匹配 h=0,K=0 与 h=1,K=2；W_enc=16 vs 1 时 generator W 固定16；h∈{1,2,4,−1} 固定K=2；K∈{1,2,4} 固定h=1；p_max sweep 固定h=1,K=2。GLIDE-0 的 K=0 是禁用采样的配置标记，不是公式的有效参数。

短窗减少了显式递推，但旧块可能携带决策相关信息。下面的条件性分析把“保留近期预测分布”与“保留旧信息对动作的作用”分成两项，说明上述消融为什么不能被解读为 h=1 的普遍最优保证。

#### Eq. 55–62：短窗何时能保留全窗决策

**要解决的问题**：避免把“少生成几步”当作无代价压缩；必须同时保存预测分布和动作所需的旧信息。

$$
\begin{aligned}
q_h(\cdot\mid c_h^{\rm enc}(H))&=q_h^F(\cdot\mid H),\\
\kappa_i(\cdot\mid b_h(c_h^{\rm enc}(H),z_{\rm rec}))
&=\bar\kappa_h^F(\cdot\mid H,z_{\rm rec})
\quad q_h^F\text{-a.s.},\\
\operatorname{TV}(\pi_i^F,\pi_i^h)
&\le\varepsilon_h^{\rm ctx}(H)+\varepsilon_h^{\rm gen}(H),\\
|J_D(\boldsymbol\pi^h)-J_D(\boldsymbol\pi^F)|
&\le 2r_{\max}\sum_{t=0}^{T-1}\gamma^t
\sum_{t'=0}^{t}\varepsilon^{\rm team}_{h,t'}\\
&\le\frac{2r_{\max}}{(1-\gamma)^2}
\max_{t<T}\varepsilon^{\rm team}_{h,t}.
\end{aligned}
$$

- **符号与来源**：q^F 是 full-completion 联合采样律，q_h^F 是积分掉旧生成块后的近期边缘分布；bar κ^F 同样边缘化旧块对动作的影响。c_enc 是采样前固定的编码条件，不是含前级生成的 c_gen。epsilon_gen 为两个近期 latent 分布的 TV，epsilon_ctx 为参考近期分布下两个 action kernel 的期望 TV（Eq. 60）。team 项是各 agent 的两类误差对可达历史取 sup 后求和。
- **逐项作用**：Eq. 58 的两条充分条件同时成立，才有 Eq. 59 的策略/回报相同。近似情况先三角不等式分解 prediction 与 decision 两类失配，再通过 joint-action coupling 累积得到 Eq. 62。
- **接到哪里**：说明 tokenizer 既要服务生成也要服务动作头，不是只保证下一 latent 预测就足够；支撑 Fig. 10 的窗口选择动机。
- **适用边界**：该分析固定网络，按每决策新抽的私有随机性比较；实现却复用位置噪声，论文明确不能不加保留采样状态就套用假设。没有证明学得 tokenizer 实际满足 Eq. 58，也未测全历史 sup；这是条件性解释，不是 h=1 无损的实证结论。

编码器能处理真实延迟输入的另一前提，是更新时已经学过缺失模式。前述 Eq. 21/36 的 masked reconstruction 就在训练这个接口；图 11 直接比较是否遮蔽与遮蔽强度。

#### Figure 11：合成遮蔽是否必要

![[assets/GLIDE/GLIDE_fig11.png]]

确认只读及时采集轨迹还不够，训练更新时看到缺失输入是否构成补偿能力的必要支撑。 横轴每序列 mask 概率上界 p_max∈{0,.25,.5,.75,1}；左为 win rate，右为 greedy agreement；每序列先抽 p_i∼Uniform(0,p_max)，所以横轴 1 不代表每个输入都被遮掉。

正文报告不 mask 时 win rate=0%，agreement≈45%；加入 mask 后约 24–32% 与 76–79%。提高上界没有单调提升，说明更重缺失训练不是充分优化规则。 澄清 TTDE 没有禁止 synthetic masking，并为 tokenizer 的缺失输入适应提供证据。该实验测试 mask 数量，不等于验证所有时序突发 mask 分布。

每个 bound 只有 seed-1 的一次训练，误差条是约 4.61–4.92M 的最后四个 checkpoint 标准差，非四个独立种子。其 cap=8，不能直接把均值和 cap=16 的 Table 1 对齐；也不能把 p_max=0 当成完全无辅助目标的普通 QMIX。

#### Eq. 65：短窗口到底减少哪部分计算

**要解决的问题**：解释 h 和 K 的成本差异，并界定论文能支持的效率结论。

$$
\begin{aligned}
\mathcal W_h&=N_{\rm query}h_{\rm eff}(K+1),\\
\mathcal S_h&=h_{\rm eff}(K+1).
\end{aligned}
$$

- **符号与来源**：N_query=BT；B 若数 joint multi-agent segments 还需乘 N。有限窗口 h_eff=min(h,W,T)，full 时 min(W,T)。W_h 数 block-query evaluations，S_h 数按 depth batch 后的串行前向层数。
- **逐项作用**：K+1 中额外的一次是 signal=1 的 feature forward；同一 depth 的独立 queries 可以 batch，后续 completion depth 必须等待先前生成。
- **接到哪里**：解释 Fig. 10 中 h/K 的计算与精度取舍。单次决策的最大有效 depth 还受 t+1 限制；h=1,K=2 时每个 active query 的 dense-generation count 为 3，不含 tokenizer。
- **适用边界**：全收到的 stage 可跳过 K 次 refinement，GLIDE-0 没有生成但仍算编码和特征。因此这是 dense-active 上界式工作计数，不是每种到达模式的精确调用数，更不是端到端墙钟耗时；它不含 tokenization、reconstruction、optimization 或设备利用率。

**边界与判断**：Fig. 10 的有限窗可以优于 full，支持精度与代价折中，但不能仅由胜率曲线证实逐级误差传播这一唯一解释。Fig. 11 的多 checkpoint 不是多训练种子；充分上下文条件没有被实证证明，实现噪声复用也与 fresh-draw 分析不同。短窗的工程价值成立于这些有限范围内。

## 训练与推理闭环

1. **及时采集**：固定当前训练策略与环境交互时读及时观测，收集包含局部观测、已执行联合动作、奖励、done 和全局状态的 replay。网络更新中的 mask 不改变这批数据的采集协议（Fig. 13）。
2. **一个 batch**：抽 replay 序列与每个 agent/sequence 的 mask 概率；先采好有效 batch 的 mask、插值变量和噪声，再分 micro-batch。完整/masked 两支共享 tokenizer，完整目标 detach；固定 decoder history 也 detach。按 h 从旧到新完成块，每级保留当前梯度但 detach 前级，再读动作特征。
3. **联合优化**：算完整和 mask 重建、endpoint、finite-sample、generated-observation 重建，以及 online/target 配对噪声下的 one-step TD；各类 loss 对有效位置做平均。微批梯度累积后一次 AdamW 更新，按周期更新 target。虽然是总损失联合训练，梯度隔离使它并非跨全部预测历史端到端 BPTT（Algorithm 1、Table 3）。
4. **延迟执行**：新到包按生成位置回填、刷新因果后缀，保留固定前缀；对新位置抽噪声，对仍在缓存的位置复用噪声。h=1 时只补当前缺失块，其余由 bar z 表示；完整读一次 feature 后取合法 greedy action，将真实执行动作写入本地历史。执行完释放 generated cache，不改权重（Algorithm 2）。
5. **设计必要性**：masked tokenizer 提供历史表征，generation 提供动作条件当前补偿，reconstruction 让表示留住观测内容，TD 决定哪些表示影响团队行为。只有 tokenizer 是 GLIDE-0；仅加大 mask 也不等同于训练出好的生成器；只提高 K 又不能弥补旧上下文缺信息。这四条职责在 Fig. 10–11 分别受到部分检验。

#### 跨创新的证据如何闭合

Table 1 先给出“及时训练后延迟测试仍有收益”的任务级证据；GLIDE-0 对照让收益不完全归因于 tokenizer 架构。原文的多参数和跨分布测试仍属于有限测试族。重点看的 Fig. 8 在同一权重和轨迹上关闭生成，连接补偿误差与动作变化，是机制检验最强的一环。Fig. 10 把编码历史、单块 refinement、跨块 horizon 分开；Fig. 11 又证明缺失输入训练重要。Table 2 给第二 learner 的可迁移性例子。

这条证据链没有证明 flow 生成优于同算力 deterministic predictor、Gaussian latent predictor 或 diffusion alternative；没有对所有 loss 独立必要性做完整消融；也没有证明理论充分条件在训练后成立。对这些未验证点应写成后续需要的对照，而不是已经存在的失败。

#### 附录 Fig. 17 的跨条件比较

17 中 N(1,1) 处 GLIDE 在 5m_vs_6m 为 58.59%、MMM2 为 85.94%，明显不同于 Table 1 的 22.9%、49.2%。它们可作为该图协议下的补充趋势，但稿件未给足这两个展示值与主表种子/版本逐项对应关系，不能并列成同口径重复验证。E.5 说 mean sweep 到 8，图实际可见横轴只标 0…4，也需记录。

- **Table 5 / 超参**：已在实验设置列出全套关键行；所有启用辅助权重为 1，p_max=.9，5M 训练预算。设备、吞吐、部署耗时仍未量化。

## 局限、假设与可复现性

### 作者明确承认的限制

Sec. 6 承认补偿依赖局部历史的预测信息，长缺口增大不确定性，任务动力学变化会破坏及时经验中的关系；实现要求 generation timestamps 和 bounded delay。建议按预测不确定性自适应 completion window。关于 backbone 的文字提到 QMIX，但正文 Table 2 已增加 VDN，故应理解为验证以 QMIX 为主，而非完全没有其他 learner。

### 基于证据的进一步判断

1. **我的推断：更接近条件状态估计，而非泛化世界模拟器。** 生成器只重建局部观测 latent，没有报告生成奖励、完整联合状态或长轨迹规划的能力。把它学成执行补偿器合理，但不能凭 world-model 联系就宣称可通用想象规划（Sec. 4、Table 4）。
2. **我的推断：mask 分布与 delay 规则仍构成设计先验。** 未在真实延迟环境收集训练数据是真；选择 W/h/p_max、已知 cap 与 freshest interface 仍把部署结构编码进系统，并不等于无先验应对任何延迟（Appendix C.1、E）。
3. **我的推断：当前 legal mask 是需要额外消融的信息通道。** SMAC 可用动作与当前战斗状态有关，及时 mask 可能帮助避免无效动作；这不证明收益来自泄漏，但限定其实际机器人系统能否提供同样接口（Eq. 24、Appendix D.1）。
4. **我的推断：生成分布保真证据不足。** endpoint/sample MSE 和 action agreement 能检验补偿有用性，却不能验证多峰条件分布被保持；特别是独立采样后对单真值的 MSE 可能鼓励条件均值。需要校准、多样性或相同预算非生成模型对照才能判定随机条件流的必要性（Eq. 37–38）。
5. **我的推断：短窗理论不能直接当作算法保证。** Eq. 58 假设正好保留近期边缘与边缘化动作 kernel；学习目标没有直接最小化这两个 TV sup。实现的噪声复用与理论 fresh randomness 也明确不同，论文对此已有说明，不能把这个条件差异误指为隐藏错误（Appendix C.2）。

### 可复现性

- **已给出的内容**：Algorithm 1–2、网络维度、mask 概率、四类辅助监督、关键 detach 路径、目标网络周期、训练步数、主表 seeds/episodes/checkpoint 规则，以及 delivery wrapper 的语义。
- **代码状态**：作者给出匿名评估入口，声称训练代码待录用后发布；本次未下载或运行，仓库实际内容和可用性未核实。没有据文献页眉补造正式发表信息或作者身份。
- **需要先澄清**：MPE1/MPE2 的场景配置与 MPE1 符号；主表与 Fig. 17 的模型/种子对应；Fig. 6 的 6M 横轴与 5M 主预算；Fig. 10(b)(c) 的训练种子与误差条；Figure 5/7 的 GLIDE-1 简写究竟是否均为 K=2；默认 cap16 与部分 diagnostics cap8 不混用。
- **复现顺序建议**：先固定一个 8m_vs_9m checkpoint，配对做 generation on/off、保留同噪声与合法动作 mask，验证 Eq. 64 当前 MSE 与 Eq. 63 action agreement；再独立训练 GLIDE-0/1.2 四种子；最后比较相同 wall-clock 或相同 forward budget 的不同 h/K。这里是阅读后的建议，本次没有执行训练或评估。
- **已有笔记保护**：本论文未找到已有 GLIDE 主笔记；新增此文件。RDC、RLDelayedObservations 等既有论文笔记保持原文；只对实际关联概念增补代表工作和机制说明。

## 关联笔记与概念

### 前置与对比工作

- [[RDC]]：对比 learned compensation 的观测接口与训练协议；不能把 RDC-ori 和 timely adaptation 混为同一基线。
- [[RLDelayedObservations]]：同样以 world-model 式时序推断处理观测延迟；本文关注多 agent 的及时训练/延迟执行与短 latent completion。

### 核心概念

- [[Timely Training and Delayed Execution]]：限定训练数据与部署参数更新条件。
- [[Masked Causal Tokenizer]]：压缩含 mask 的可见历史，减少显式生成链。
- [[Generative Latent Delay Compensation]]：以过去已执行动作条件生成当前潜表示。
- [[Flow Matching]]：本文采用 endpoint prediction 与有限步采样，而非直接 velocity head。
- [[QMIX]]：将本地补偿特征接到合作值分解；mixer 仅训练使用。
- [[Delay Compensator]]：本文属于潜空间生成式补偿，与 RDC 的观测/实体重建接口不同。

## 速查卡片与自测问题

> [!summary]
> - **问题**：timely trajectories 训练固定合作策略，部署面对未预设的局部观测延迟。
> - **核心机制**：masked causal history + 动作条件 endpoint flow + 最近 h 个位置生成 + QMIX。
> - **关键证据**：三个延迟 SMAC 均值改善；同权重 on/off 的 action agreement 与 latent error 配对变化。
> - **边界**：有时间戳、有界 delay、当前 legal mask；有限分布测试、方差大、无端到端耗时；MPE 非全面最佳。

1. **TTDE 与随机遮蔽矛盾吗？** 不矛盾：采集 rollout 是及时的，网络更新时合成 mask；执行不能拿真实未到观测或改权重。
2. **h、K、W、W_enc 各控制什么？** 跨位置生成数量、单位置 refinement、generator 直接注意范围、tokenizer 直接注意范围；h=1 不等于只读一个历史位置。
3. **为什么 rec=1 的 bar z 仍可能不同于 timely latent？** causal 编码还依赖更早位置，那里可能仍为 mask；单帧直接编码的零误差结论不能无条件复用。
4. **为什么 generation=off 不等于普通 QMIX？** GLIDE-0 与同权重 off 路径仍保留 tokenizer 和 generator feature network，前者还经过不同训练。
5. **预测 MSE 更低为什么未必保证 greedy 动作相同？** 最优与次优 Q margin 很小时，微小输入误差仍可越过 argmax 边界；Eq. 49 保留小 margin 概率项。
6. **为什么短窗理论需要两个条件？** 既要保留近期 latent 的边缘分布，也要保留旧生成块对动作特征的作用；只预测对当前 latent 不够。
7. **主实验、Fig. 8 和 Fig. 11 的误差条各是什么？** 主表四训练种子 SD；Fig. 8(a) 单模型 episode bootstrap CI，8(b) 四模型 episode MSE；Fig. 11 同一训练运行的四个晚 checkpoint SD。
8. **优先补什么实验证据？** 同计算预算非 flow predictor、跨种子 mask/h/K 对照、真实端到端耗时、当前 legal mask 可用性敏感度；先澄清 MPE 与附录统计口径。
