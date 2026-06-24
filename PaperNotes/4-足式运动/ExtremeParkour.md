---
title: "Extreme Parkour with Legged Robots"
method_name: "ExtremeParkour"
authors: [Xuxin Cheng, Kexin Shi, Ananye Agarwal, Deepak Pathak]
year: 2023
venue: "arXiv"
tags: [quadrupedal-locomotion, parkour, reinforcement-learning, vision-based-control, sim-to-real, agile-locomotion]
zotero_collection: ""
image_source: local
paper_url: https://arxiv.org/abs/2309.14341
arxiv_html: https://arxiv.org/html/2309.14341
created: 2026-06-24
---

# 论文笔记：Extreme Parkour with Legged Robots

> arXiv 版本发布日期：2023-09-25。项目页：https://extreme-parkour.github.io/ ，代码仓库：https://github.com/chengxuxin/extreme-parkour

## 元信息

| 项目 | 内容 |
|------|------|
| 题目 | Extreme Parkour with Legged Robots |
| 方法/系统名 | ExtremeParkour |
| 作者 | Xuxin Cheng, Kexin Shi, Ananye Agarwal, Deepak Pathak |
| 机构 | Carnegie Mellon University |
| 年份 | 2023 |
| 发表位置 | arXiv preprint |
| 链接 | [Paper](https://arxiv.org/abs/2309.14341) / [HTML](https://arxiv.org/html/2309.14341) / [Project](https://extreme-parkour.github.io/) / [Code](https://github.com/chengxuxin/extreme-parkour) |
| 相关方向 | quadrupedal locomotion / parkour / RL / vision-based control |

---

## 讲解摘要

这篇论文想做的不是“让四足机器人走稳”，而是让一台低成本、执行器不精确、相机也有抖动和低频延迟的 Unitree A1，直接从单个前视深度相机输入里学会高跳、跨沟、斜坡转向和倒立行走这类极限 parkour 动作。作者核心上放弃了传统的显式建图和轨迹规划，把问题改写成一个端到端的视觉运动控制问题：先在仿真里用带特权信息的 teacher 学会“怎么跳、朝哪跳”，再把它蒸馏成只靠深度图、[[Proprioception]] 和历史信息运行的 student。结果是，机器人能跨过约 2 倍自身长度的沟壑、跳上约 2 倍自身髋部高度的台子，并在多个真实障碍上比人工给方向或去掉边缘惩罚的基线更稳。

核心贡献：

1. **问题定义/切入点**：把 parkour 从“地图 + 规划 + 控制”的模块化流水线，改成端到端视觉强化学习问题。
2. **方法设计**：提出两阶段蒸馏框架，让策略不仅蒸馏动作，还蒸馏 obstacle-conditioned 的 heading 预测。
3. **训练关键点**：提出统一的内积式 reward 设计和自动地形 curriculum，让高跳、长跳、斜坡转向、手倒立等行为从同一策略中涌现。
4. **实验结论**：在仿真和真实世界里都优于 NoInner、NoClear、NoDir 等基线，真实最难障碍上的成功率优势大约在 20%-80%。
5. **可借鉴点**：对四足 extreme locomotion 来说，heading prediction 和 foot-edge safety reward 不是细节，而是能不能 sim-to-real 的核心。

---

## 为什么要做这件事

### Introduction 里的问题动机

传统 legged parkour 方法往往依赖高精度感知、显式地形图和事先测量好的障碍配置，再通过优化或规划器提前算好动作。这在实验室可控场景里可以成立，但一旦障碍位置、摩擦、斜率或接近角度变化，整条感知到规划链路都会变脆。作者抓住的点很明确：parkour 不是普通 locomotion，因为机器人常常必须提前几步就决定起跳点、起跳姿态和跨越角度，失误一次就直接失败，没有“边走边修”那么大的容错空间。

### Related Work 里的历史脉络

相关工作大致分三类。第一类是显式地图和模型控制路线，优点是解释性强，但很依赖高质量地图和准确状态估计。第二类是基于 [[Reinforcement Learning]] 的 perceptive locomotion，通过 elevation map 或视觉增强复杂地形行走能力，但多数仍停留在“走过去”而不是“精准跳过去”。第三类是端到端视觉 locomotion 和 [[Teacher-Student Learning]]，teacher 用 [[Scandots]] 等特权地形表示训练，student 再从图像模仿 teacher。本文是在第三类上继续推进，但把任务从一般越障提升到了极限 parkour。

### 本文要填的 gap

- Gap 1: 显式 elevation map 在低频、抖动、噪声大的深度相机下误差很大，难以支撑极限跳跃。
- Gap 2: parkour 需要机器人自己决定朝向，人工提供 heading 在斜坡跳跃和大跨步时不够精确。
- Gap 3: 不同动作类型差异很大，高跳、跨沟、倒立行走难以靠多套 reward 分别手工工程化后再拼接。

### 作者的核心假设

如果策略能在仿真中先借助特权地形表示学到稳定的动作与 heading，再蒸馏到部署可得的深度图输入，并且 reward 设计能直接把“往哪里走”和“不要踩边缘”编码进学习目标，那么同一个神经网络就能学出多类极限 parkour 技能。这个假设成立的前提是：视觉输入足够覆盖起跳前的关键几步，且仿真中的 actuation / latency randomization 足够接近真实系统。

---

## 方法与推理过程

### 符号与变量约定

文中 phase 1 的策略输入包括机器人本体观测 $x$、[[Scandots]] 表示 $m$、目标 heading $\hat d$、风格开关 $W$ 和目标速度 $v_{cmd}$。机器人在世界坐标系中的当前位置为 $x$，下一个 waypoint 为 $p$，则 waypoint heading 为

$$
\hat d_w = \frac{p - x}{\|p - x\|}
$$

速度向量记为 $v \in \mathbb{R}^2$。Phase 2 中 student 需要从深度图预测 heading，预测结果记为 $\theta^{pred}$。部署时真正送进 student 的 heading 观测记为 $obs_\theta$。

### 关键算法结构图解读

![Training overview](../assets/ExtremeParkour/training_overview.png)

- **图中数据流**：Phase 1 用 [[Scandots]]、oracle heading 和 [[Proprioception]] 输入 actor，先通过 RL 学出 teacher action。Phase 2 把 actor 深拷贝一份，用深度图编码网络和 GRU 替代原先的特权 exteroception，同时再加一个 heading prediction 分支，最终输出 student action。
- **每个模块的作用**：上半部分 teacher 负责“把极限 parkour 的正确动作学出来”；下半部分 student 负责“在真实部署能拿到的输入下复现这些动作，并自己预测朝向”。
- **为什么这个结构适合本文任务**：parkour 中最难的是起跳时机和起跳角度。只蒸馏动作不够，因为 heading 本身也是策略成功的一部分。本文实际上蒸馏了“动作 + 决策朝向”两个层面。

### 方法总览

整个方法分两阶段。Phase 1 是带特权信息的 RL：输入 scandots、waypoint heading 和本体状态，输出关节控制，借助 [[Regularized Online Adaptation]] 估计环境变化。Phase 2 是部署策略蒸馏：用深度图替代 scandots，并把“应该朝哪个方向起跳”也变成网络要预测的对象。为了避免 student 早期 heading 预测太差把动作分布带偏，作者引入 mixture of teacher and student 的观测混合机制，只在预测 heading 跟 oracle 足够接近时才让 student 自己吃自己的预测。

### 推理链

1. **问题约束**：极限跳跃和斜坡转向要求提前规划步态与起跳角度，且真实机器人感知和执行都有明显噪声。
2. **设计选择**：先用特权表示把策略学稳，再蒸馏到深度图；同时把 heading 也作为可学习量而不是人为输入。
3. **为什么这样设计**：这避免了低质量深度直接建图带来的误差累积，也避免人类操作者在关键时刻给错方向。
4. **与已有方法的区别**：不是仅靠 depth imitation 学动作，也不是继续依赖 elevation map；它把 heading autonomy 当成核心能力。
5. **可能的代价**：训练依赖 waypoint 构建和仿真 curriculum；部署时也仍然需要深度图能看到足够远的障碍几何。

### 核心模块

#### 模块 1：统一内积式 reward

- **解决的问题**：不同 parkour 行为差异太大，单独为每种动作写 reward 容易碎片化。
- **输入/输出**：输入是速度、waypoint heading、脚触地状态和脚落点位置；输出是统一标量 reward。
- **内部逻辑**：核心速度奖励写成 $r_{tracking} = \min(\langle v, \hat d_w \rangle, v_{cmd})$，直接在世界坐标系中鼓励机器人沿 waypoint 方向前进。
- **为什么可能有效**：内积 reward 不需要人工指定每一步脚该怎么摆，而是把“沿正确方向高速前进”作为抽象目标，让跳跃、高抬腿、扭转朝向等细节自然涌现。
- **可能失败场景**：如果 waypoint 布置本身不合理，策略会学到对 waypoint 的投机动作而非对障碍几何的泛化理解。

#### 模块 2：边缘安全项和风格项

- **解决的问题**：单纯最小能耗会诱导机器人贴着边缘踩，真实世界很容易失足。
- **输入/输出**：输入是脚接触指示 $c_i$ 和脚位置 $p_i$；输出是 clearance penalty。
- **内部逻辑**：作者定义

$$
r_{clearance} = - \sum_{i=0}^{4} c_i \cdot M[p_i]
$$

其中 $M[p_i]$ 表示脚是否落在离边缘 5cm 内。额外还加了一个 stylized reward，在 $W=1$ 时鼓励机器人前向轴对齐给定方向，用来学 handstand。
- **为什么可能有效**：它不是事后纠偏，而是直接把“别踩边缘”变成训练目标，因此 sim 里学出的落脚习惯更接近真实可行解。
- **可能失败场景**：过强的 clearance 约束可能让策略保守，错过极限但可行的起跳位置。

#### 模块 3：深度蒸馏与 heading 蒸馏

- **解决的问题**：真实机器人拿不到 scandots 和 oracle heading。
- **输入/输出**：输入是深度图与 [[Proprioception]] 历史，输出是动作和预测 heading。
- **内部逻辑**：深度 backbone 用 convnet + GRU；动作监督用 [[DAgger]]；heading 采用 mixture of teacher and student 策略：

$$
obs_\theta =
\begin{cases}
\theta^{pred}, & \text{if } |\theta^{pred} - \hat d_w| < 0.6 \\
\hat d_w, & \text{otherwise}
\end{cases}
$$

- **为什么可能有效**：动作蒸馏和 heading 蒸馏耦合很强。如果一开始就强制 student 只吃自己的错误 heading，teacher 给出的动作标签会越来越失真。MTS 相当于给 student 一个稳定的 curriculum。
- **可能失败场景**：当部署场景超出训练视角，深度图对 heading 的判断失真时，动作依旧会跟着偏掉。

### 关键公式或算法（按需）

#### waypoint tracking reward

$$
r_{tracking} = \min(\langle v, \hat d_w \rangle, v_{cmd})
$$

- **这一步在方法链条中的位置**：是所有 parkour 技能共享的主驱动力。
- **符号含义**：$\langle v, \hat d_w \rangle$ 表示当前速度在期望方向上的投影。
- **直觉解释**：只奖励“朝正确方向跑得快”，把具体怎么摆腿交给策略自己发现。

#### mixture-of-teacher-and-student heading

$$
obs_\theta =
\begin{cases}
\theta^{pred}, & |\theta^{pred} - \hat d_w| < 0.6 \\
\hat d_w, & \text{otherwise}
\end{cases}
$$

- **这一步在方法链条中的位置**：属于 Phase 2 的关键稳定训练机制。
- **符号含义**：$\theta^{pred}$ 是 student 预测的 yaw，$\hat d_w$ 是 oracle waypoint direction。
- **直觉解释**：先让 student 在“接近正确”时逐步接管 heading，避免一开始因为方向预测太烂把模仿学习带崩。

---

## 结果展示

### 关键图表解读

![Simulation terrains](../assets/ExtremeParkour/sim_terrains.jpg)

这张图对应论文里的 terrain setup。作者没有把训练场景简化成固定箱子，而是同时构造 tilted ramp、hurdle、gap 和 step 四类障碍，并用 waypoint 把可行运动方向编码进环境。这里最值得注意的是：waypoint 不是给人看的标签，而是 teacher 在 phase 1 中定义 heading 的“几何监督”。

### 主结果

从 capability 展示上，论文最醒目的结果是：

- 高跳：可跳上 $0.5$m 高台，约为机器人髋部高度的 $2\times$。
- 长跳：可跨越 $0.8$m 缺口，约为机器人身体长度的 $2\times$。
- 斜坡：可在倾斜 ramp 上完成需要快速转向的跳跃。
- 倒立：可从四足步态平滑切换到前足支撑的 handstand walk。

仿真中的总体对比如下：

| 方法 | 总体 MXD ↑ | 总体 MEV ↓ | 说明 |
|------|------------|------------|------|
| Ours | $0.98 \pm 0.09$ | $0.03 \pm 0.18$ | 位移高且边缘踩踏少 |
| NoInner | $0.75 \pm 0.36$ | $0.04 \pm 0.20$ | 缺少内积方向约束后，step 场景几乎失效 |
| NoClear | $0.99 \pm 0.06$ | $0.08 \pm 0.32$ | 位移接近，但踩边更多，真实不稳 |
| Noisy | $0.82 \pm 0.29$ | $0.20 \pm 0.50$ | 依赖噪声地图的模块化路线明显更差 |

**结果说明了什么**：本文的关键不是“跑得最远”单一指标，而是在保持高位移的同时把边缘踩踏压低。NoClear 很能说明问题，它的 MXD 很高，但 MEV 明显恶化，说明真实极限 parkour 里“能过去”和“过去得稳”不是一回事。

### 消融实验

- **去掉内积方向 reward（NoInner）**：在 step 地形上从 $0.99 \pm 0.07$ 掉到 $0.14 \pm 0.00$，说明 parkour 里方向定义本身就是核心监督，而不是辅助项。
- **去掉脚边缘惩罚（NoClear）**：总体位移不差，但 MEV 从 $0.03 \pm 0.18$ 变成 $0.08 \pm 0.32$，说明策略会学到更危险的“贴边省力”落脚方式。
- **heading distillation 对比**：Mask 和 Both 的 MXD 分别只有 $0.05 \pm 0.07$ 与 $0.12 \pm 0.07$，而 Ours 为 $0.92 \pm 0.19$，几乎追平 Oracle 的 $0.94 \pm 0.19$。这直接支持了作者提出的 MTS heading 训练策略。

### 定性结果 / 图片设计

![Real-world results](../assets/ExtremeParkour/real_world_results.png)

- **图在讲什么**：四类真实障碍上，作者比较了 Ours、NoClear、NoDir 以及并发工作 Zhuang et al. 的成功率曲线。
- **图如何服务论文叙事**：它不仅说明本文“能做 parkour”，还说明“自己预测 heading”这件事在 hardest cases 上直接决定成败，尤其是 gap 和 tilted ramp。
- **图示设计评价**：这张图把难度轴、成功率和实物障碍照片放在一起，叙事很强；但样本量只有每档 5 次试验，统计置信度有限。

![Handstand transition](../assets/ExtremeParkour/handstand_transition.jpg)

- **图在讲什么**：机器人从四足步态逐步把重心前移，再把后腿踢起进入 handstand。
- **图如何服务论文叙事**：它证明 unified reward 并没有把策略锁死在一种节能 gait 上，而是能涌现出风格化、非典型的动作形态。
- **图示设计评价**：定性图很有说服力，但 handstand 没有像跳跃那样给出系统化的定量基准。

### 实验设计评价

- **比较是否公平**：仿真里基线是围绕本文关键设计逐项删改，能相对干净地验证 reward 和 distillation 的作用；真实世界则只比较最相关的 NoDir、NoClear 和并发工作，方向是对的。
- **指标是否足够**：MXD + MEV 的组合比单纯 success/failure 更好，因为它把“是否贴边”这种真实可迁移性问题显式量化了。
- **是否覆盖真实边界**：真实实验覆盖了 hurdle、step、gap、tilted ramp，已经很强；但仍主要是预设障碍课程，还没完全进入开放、动态的真实户外 parkour。

---

## Conclusion

### 论文自己的结论

作者认为，一个直接从深度图到动作的端到端 RL 框架，可以在低成本、低精度四足机器人上实现此前更像高端平台专属的极限 parkour 能力。关键支撑点是统一 reward、自动地形 curriculum，以及能同时蒸馏动作和 heading 的两阶段训练。

### 论文承认的不足

论文没有系统展开长篇 limitation 小节，但从内容可以看出几个明确边界：第一，方法仍依赖训练期人为布置 waypoint 和障碍课程；第二，真实视觉频率只有 $10 \pm 2$Hz，意味着动作是靠策略鲁棒性兜住的，而不是高帧率感知；第三，论文更关注成功演示和基线对比，还没有大规模统计分析极端失败模式。

### 作者给出的未来方向

作者在 Discussion 里提到一个很自然的方向：既然机器人已经学会了极限移动，下一个问题就是让它同时具备操作能力，把类似的数据驱动方法扩展到 mobile manipulation。

---

## AI 锐评

### 这篇论文真正优秀的地方

1. **把 heading autonomy 讲成了主线**：很多视觉 locomotion 工作默认方向命令由外部给定，这篇论文明确指出 parkour 里“朝哪跳”本身就是 hardest part，这个 framing 很强。
2. **reward 设计有工程穿透力**：inner-product reward 和 clearance penalty 都不复杂，但每一个都直击真实失败模式，而不是只在仿真指标上做文章。
3. **结果很会选证据**：高跳、长跳、斜坡转向、handstand 四个案例刚好覆盖了 vertical、horizontal、yaw adjustment 和 stylized gait 四种不同难点。

### 主要不足

1. **开放场景泛化还没被真正证明**：虽然作者强调 end-to-end 和泛化，但实验仍是有限类别障碍课程，并不是任意几何体或动态障碍。
2. **成功率统计偏小样本**：真实世界每档只做 5 次试验，足以展示趋势，但还不足以支撑很细的稳定性结论。
3. **方法对训练环境设计仍有较强依赖**：waypoint、curriculum 和 terrain family 的构造其实带有很多 task prior，这不算致命问题，但意味着它不是“无工程”方法。

### Claim-Evidence 对齐

| 论文 claim | 支撑证据 | 是否充分 | 我的判断 |
|------------|----------|----------|----------|
| 低成本 A1 可以完成极限 parkour | 高跳、长跳、handstand、tilted ramp 的实机演示图和项目视频 | 充分 | 这是论文最强的部分，演示和对比都很直接。 |
| 自动 heading 预测优于人工方向输入 | NoDir 在真实 gap 和 tilted ramp 上显著更差，仿真中 Ours 接近 Oracle | 充分 | 对 parkour 来说，这个 claim 基本成立。 |
| unified reward 比传统 velocity tracking 更合适 | NoInner 在 step 场景显著失败 | 充分 | 至少对本文 terrain family 来说证据足够。 |
| 端到端 depth 优于 noisy elevation map | Noisy 在 MXD 和 MEV 上都明显更差 | 一般 | 结论成立，但比较对象仍是论文自己构造的 noisy map baseline。 |

### 一句话评价

> 这篇论文最值得学的不是“机器人跳得高”，而是它把极限 locomotion 中真正决定成败的两个隐性变量: heading autonomy 和 foot-edge safety，明确做成了可训练目标。

---

## 对我的研究有什么用

### 可以直接借鉴

- 如果你做 quadruped extreme locomotion，这篇论文最值得直接借鉴的是“先把动作 teacher 学稳，再把决定性中间量一起蒸馏”的思路，而不是只蒸馏最终 action。
- 对 sim-to-real 来说，MEV 这种“是否踩边”的中间安全指标很值得保留，因为它比单纯 success rate 更早暴露真实部署风险。
- 真实系统里把感知和控制分频运行也很有参考价值：本文 depth backbone 是 10Hz，base policy 是 50Hz，说明低频视觉并不必然阻止高动态动作。

### 需要谨慎借鉴

- 这套方法对 waypoint 和 terrain curriculum 的依赖很重。如果你的任务没有这么明确的障碍几何先验，直接照搬可能不成立。
- 本文依赖单目深度相机的前视信息；对遮挡严重、需要侧向落脚规划的场景，感知视野可能不够。
- handstand 的策略是单独通过风格项和开关训练出来的，不应误解成一个完全无条件统一技能库。

### 可以延伸的问题

- 能不能把本文的 heading distillation 推广成 contact timing、takeoff timing 甚至 landing posture 的可学习中间变量？
- 能不能把 clearance penalty 从几何规则变成 learned safety critic，在更复杂 terrain family 上自动定义“危险边缘”？
- 对 blind locomotion 或 terrain adaptation 工作，是否可以只引入本文的 heading autonomy 机制，而不必整个系统都换成 parkour curriculum？

---

## 关联笔记

- [[Scandots]]
- [[Proprioception]]
- [[Teacher-Student Learning]]
- [[Regularized Online Adaptation]]
- [[DAgger]]
