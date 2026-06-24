---
title: "World Model-based Perception for Visual Legged Locomotion"
method_name: "WMP"
authors: [Hang Lai, Jiahang Cao, Jiafeng Xu, Hongtao Wu, Yunfeng Lin, Tao Kong, Yong Yu, Weinan Zhang]
year: 2025
venue: "ICRA 2025"
tags: [quadrupedal-locomotion, visual-locomotion, world-model, sim-to-real, reinforcement-learning, terrain-adaptation]
zotero_collection: ""
image_source: local
paper_url: https://ieeexplore.ieee.org/document/11128762/
created: 2026-06-23
---

# 论文笔记：World Model-based Perception for Visual Legged Locomotion

> 正式发表：IEEE ICRA 2025，2025-05-19 至 2025-05-23

## 元信息

| 项目 | 内容 |
|------|------|
| 题目 | World Model-based Perception for Visual Legged Locomotion |
| 方法/系统名 | WMP |
| 作者 | Hang Lai, Jiahang Cao, Jiafeng Xu, Hongtao Wu, Yunfeng Lin, Tao Kong, Yong Yu, Weinan Zhang |
| 机构 | Shanghai Jiao Tong University, ByteDance Research |
| 年份 | 2025 |
| 发表位置 | IEEE International Conference on Robotics and Automation (ICRA 2025), 2025-05-19 至 2025-05-23 |
| 链接 | [IEEE Xplore](https://ieeexplore.ieee.org/document/11128762/) / [DOI](https://doi.org/10.1109/ICRA55743.2025.11128762) / [Project](https://wmp-loco.github.io/) / [Code](https://github.com/bytedance/WMP) |
| 相关方向 | quadrupedal locomotion / visual locomotion / world model / sim-to-real |

---

## 讲解摘要

这篇论文想解决的不是“怎么把相机塞进 locomotion policy”这么简单，而是视觉四足运动里一个更根本的问题：过去主流的 teacher-student privileged learning 需要先让 teacher 看仿真里的特权信息，再让 student 模仿，但 student 永远追不上 teacher，而且特权信息本身也常常设计得很别扭。WMP 的做法是换范式，不再先学 teacher 再蒸馏 student，而是直接训练一个 [[World Model]] 来吸收历史深度图和 [[Proprioception]]，让策略读这个 world model 的隐状态做决策。作者证明，这个在仿真中训练出来的模型不仅能在仿真里逼近 teacher，还能在真实 Unitree A1 上稳定过 Gap、Climb、Crawl、Tilt 这类需要提前看地形的任务。

核心贡献：

1. **问题定义/切入点**：把视觉 locomotion 的核心瓶颈定义为“如何从历史高维感知中提取对控制真正有用的信息”，而不是“如何更好地模仿 teacher”。
2. **方法设计**：提出单阶段的 world-model + policy 联训框架，用 [[Recurrent State-Space Model]] 把深度图、动作和本体感觉压进可预测的隐状态，再配合 [[Asymmetric Actor-Critic]] 学控制。
3. **实验结论**：在仿真里，相比 student baseline 更接近 teacher；在真实 A1 上，WMP 能过 85 cm 的 gap、55 cm 的 climb 和 22 cm 的 crawl，并且能处理 student 无法覆盖的 Tilt/Crawl。
4. **可借鉴点**：这篇最值得学的不是某个网络块，而是它把 MBRL 的“latent predictive state”接到四足 sim-to-real 视觉控制里的方式。

---

## 为什么要做这件事

### Introduction 里的问题动机

作者先把问题拆开来看。只靠 [[Proprioception]] 的 blind locomotion 已经能上坡、下楼梯，但一旦遇到 gap、pit、crawl 这种必须提前感知的场景，机器人等踩到再反应就太晚了，所以视觉是必要的。问题在于，直接从高维像素靠 RL 奖励学策略太低效，前视相机还会带来额外的时序记忆负担，因为机器人脚下地形往往是“之前看到、现在才踩到”。

### Related Work 里的历史脉络

相关工作基本有三条线。第一条是 blind locomotion，依赖奖励设计、[[Domain Randomization]] 和 curriculum，把控制做得很强，但遇到需要提前看路的地形就不够。第二条是 privileged learning，典型做法是 teacher 看仿真里的 [[Scandots]] 或障碍几何，student 再从深度图模仿 teacher；它确实让视觉 locomotion 可训练，但 teacher 和 student 之间天然有信息鸿沟。第三条是 MBRL / Dreamer 系 world model，擅长在部分可观测和像素输入条件下学习 latent dynamics，但此前很少真正在视觉四足 locomotion 这种高频控制任务里落地。

### 本文要填的 gap

- Gap 1: teacher-student 框架的最优性上限被信息不一致卡住，student 很难真正达到 teacher 水平。
- Gap 2: privileged information 往往需要手工设计，而且像 scandots 这类表示对 Tilt、Crawl 这种场景表达力不够。
- Gap 3: 视觉信息本身是高维时序信号，现有方法缺少一个“既能压缩过去观测、又能服务当前控制”的统一表征。

### 作者的核心假设

作者的隐含假设是：如果一个 [[World Model]] 能把历史深度图、动作和 proprioception 压缩成近似 Markov 的 latent state，那么这个 latent 就足以替代 teacher 所依赖的大部分人工 privileged information，进而让策略更自然地学控制。这个假设一旦不成立，WMP 会在两类地方吃亏：一类是 world model 预测不准导致 latent 表征失真，另一类是场景需要比当前观察窗口更长的先验规划。

---

## 方法与推理过程

### 符号与变量约定

论文把任务建模成 [[Partially Observable Markov Decision Process]]。状态记为 $s_t$，观测记为 $o_t$，动作记为 $a_t$。在视觉四足里，$o_t = (o_t^p, o_t^d)$，其中 $o_t^p$ 是 proprioception，$o_t^d$ 是深度图；训练时还额外有只在仿真可见的 privileged information $o_t^s$，如 [[Scandots]]、足端接触力和随机化物理参数。世界模型内部维护确定性 recurrent state $h_t$ 和随机 latent state $z_t$；策略真正消费的是 stop-gradient 后的 recurrent feature，而 critic 则同时读取 latent 表征和 privileged information。

### 关键算法结构图解读

![WMP framework|697](../assets/WMP/overview.png)

- **图中数据流**：深度图 $o_t^d$ 和本体感觉 $o_t^p$ 先经过 encoder，结合前一时刻动作 $a_{t-1}$、随机 latent $z_{t-1}$ 与 recurrent state $h_{t-1}$，更新得到新的 $h_t$；再由 posterior / prior 预测 $z_t$，decoder 重建观测。actor 读取 $(o_t^p, \text{sg}(h_t))$ 输出动作，critic 读取 $(h_t, z_t, o_t^s)$ 评估 value。
- **每个模块的作用**：encoder 负责把高维视觉和低维 proprioception 编码进 latent；GRU recurrent core 负责保存跨时间的环境上下文；prior/posterior 负责做 latent dynamics 和 future prediction；actor 把“世界理解”转成控制；critic 用 privileged information 稳定 PPO 训练。
- **为什么这个结构适合本文任务**：视觉四足里最关键的信息不是“当前一帧长什么样”，而是“过去几帧里地形和身体怎么相对运动”。WMP 用 recurrent latent state 来存这条历史链，比让 student 直接模仿 teacher 更贴近任务本身。

### 方法总览

WMP 本质上是一个“世界模型做表征、model-free PPO 做控制”的混合方案。它不是用 learned model 在 latent space 里 imagined rollouts 训练 policy，而是只用仿真器采样真实轨迹，同时让 RSSM 学会预测未来观测。这样做的动机很务实：在仿真里采样本来就便宜，world model 的价值主要不在“省采样”，而在“提供一个比 teacher-student 蒸馏更自然的历史表征”。

### 推理链

1. **问题约束**：前视深度图是高维且时序错位的，脚下地形常常来自数百毫秒前看到的内容。
2. **设计选择**：用 [[Recurrent State-Space Model]] 维护 latent belief state，而不是直接让 CNN-RNN policy 从奖励端到端硬学。
3. **为什么这样设计**：RSSM 同时受重建误差和 prior-posterior 对齐约束，逼 latent 既保留视觉几何，又能做 open-loop prediction。
4. **与已有方法的区别**：teacher-student 关注“像 teacher 一样做动作”，WMP 关注“像世界模型一样理解环境”。
5. **可能的代价**：系统更复杂，板载部署仍受视觉获取和 world model 推理延迟约束，所以作者不得不降低 model update frequency。

### 核心模块

#### 模块 1：[[Recurrent State-Space Model]]

- **解决的问题**：把历史视觉和本体感觉压成一个可预测、可控制的 latent state。
- **输入/输出**：输入为上一步动作 $a_{t-1}$、上一时刻 latent $(h_{t-1}, z_{t-1})$、当前观测 $(o_t^p, o_t^d)$；输出新的 $(h_t, z_t)$ 以及重建观测 $\hat{o}_t$。
- **内部逻辑**：GRU 先更新确定性 state $h_t$；posterior 用当前观测推断 $z_t$；prior 不看当前观测，仅凭历史和动作预测 $z_t$；decoder 用 latent 重建感知。
- **为什么可能有效**：如果 prior 能逼近 posterior，说明 latent 里确实存下了足够支持 future prediction 的信息，这比单纯行为克隆 teacher 的监督更贴近“环境理解”。
- **可能失败场景**：新环境视觉统计和仿真偏差太大，或者需要超长时域记忆时，latent 可能不再稳定。

#### 模块 2：[[Asymmetric Actor-Critic]]

- **解决的问题**：在保持部署时只用真实可得输入的同时，尽量让训练稳定。
- **输入/输出**：actor 输入 $(o_t^p, \text{sg}(h_t))$，critic 输入 $(h_t, z_t, o_t^s)$。
- **内部逻辑**：actor 被强制只依赖 world model 提供的抽象表征和 proprioception；critic 在训练中额外看 privileged information，帮助 value 估计更准。
- **为什么可能有效**：critic 不需要部署，可以吸收仿真中的额外信息来降低 PPO 方差；actor 则始终对齐实机可用输入。
- **可能失败场景**：如果 critic 过度依赖 privileged information，而 actor 的 latent 又学得不够，会出现 value 学得很好但 policy 泛化不足。

#### 模块 3：AMP-style locomotion reward

- **解决的问题**：纯任务奖励容易学出能过障但动作僵硬、抖动或不自然的 gait。
- **输入/输出**：输入为状态转移 $(s_t, s_{t+1})$，输出一个由判别器给出的风格奖励。
- **内部逻辑**：作者在速度跟踪奖励之外加入 [[Adversarial Motion Priors]] 风格项，让策略靠近参考运动分布。
- **为什么可能有效**：world model 解决“看懂地形”，AMP 解决“走得像样”，两者分工清晰。
- **可能失败场景**：如果参考动作分布和目标任务不匹配，AMP 奖励会压制某些本来必要但不够“自然”的动作。

### 关键公式或算法（按需）

#### RSSM 训练目标

$$
\mathcal{L}_{wm}
=
\sum_t
\Big(
\mathcal{L}_{rec}(o_t, \hat{o}_t)
+
\beta \, D_{KL}\big(q(z_t \mid h_t, o_t)\,\|\,p(z_t \mid h_t)\big)
\Big)
$$

- **这一步在方法链条中的位置**：这是 world model 学“能重建、能预测”的核心目标。
- **符号含义**：$\mathcal{L}_{rec}$ 是观测重建误差，$q$ 是 posterior，$p$ 是 prior。
- **直觉解释**：posterior 要足够解释当前观测，prior 又要尽量在看不到当前观测时预测到同样的 latent，这样 latent 才真正携带了环境动力学。

#### Actor / Critic 输入设计

$$
\pi(a_t \mid o_t^p, \mathrm{sg}(h_t)),
\qquad
V(h_t, z_t, o_t^s)
$$

- **这一步在方法链条中的位置**：把“表征学习”接到“控制学习”的接口定义。
- **符号含义**：$\mathrm{sg}(\cdot)$ 是 stop-gradient，阻止 PPO 训练直接破坏 world model latent。
- **直觉解释**：policy 用 latent，但不反向改写 latent 训练目标，避免控制损失把表征学偏。

---

## 结果展示

### 关键图表解读

![Simulation comparison table](../assets/WMP/simulation_table.png)

- **Table I（仿真对比）**：指标是 RL return 和 velocity tracking error，比较对象包括 Teacher、Student、Blind、WMP w/o Prop 和 WMP。作者的核心结论不是“WMP 比所有人都高”，而是“WMP 与 Teacher 的差距远小于 Student 与 Teacher 的差距”，这正好对应它想替代 privileged imitation 的 claim。
- **Figure 5（真实世界长时预测）**：给定初始观测和动作序列，让 world model 不看中间真实深度图直接预测后续深度图。作者强调即便障碍外形没完全对上，关键可通行缝隙的位置和朝向依然对得很准，这支持了“latent 预测抓住控制相关几何”。
- **Figure 6（真实机器人成功率）**：按地形难度分层统计十次试验成功率。WMP 不只是平均更高，而是在 Tilt 和 Crawl 这类 student 根本不适用或明显失效的地形上仍保持可用。

### 主结果

仿真里，WMP 在大多数地形上同时拿到更高 return 和更低 tracking error；更关键的是，作者明确指出 WMP 到 Teacher 的差距明显小于 Student 到 Teacher 的差距。这个结果直接支撑了论文最重要的论点：如果把训练重点从“模仿 teacher”换成“学习 latent world understanding”，视觉 policy 更接近最优控制。

真实机器人上，WMP 成功穿越了五类逐级增难的地形，其中论文给出的代表性成绩是：

| 场景 | WMP 实机能力 | 说明 |
|------|------|------|
| Gap | 85 cm | 约为 2.1 倍机器人身长 |
| Climb | 55 cm | 约为 2.2 倍机器人高度 |
| Crawl | 22 cm | 约为 0.8 倍机器人高度 |
| Outdoor stairs / grass / gravel | 成功 | 室外公园环境中行为稳定 |

**结果说明了什么**：这些结果说明 WMP 真正提升的是“提前理解并利用地形信息”的能力，而不只是把学生策略在简单场景上调得更稳。

### 消融实验

- **去掉 depth image（Blind）**：除 Slope 外性能显著下降，说明 challenging terrain 上“提前看见”仍是决定性信息源。
- **去掉 proprioception（WMP w/o Prop）**：性能也下降，但幅度小于去掉视觉，说明 world model 不只在做视觉记忆，也在用 proprioception 补物理状态和接触上下文。
- **改变 model interval**：interval 越小，仿真 reward 往往越高；但实机上视觉采集和推理总延迟约 40 ms，所以作者选 0.1 s 作为精度与部署成本的折中。
- **改变训练序列长度**：1 秒历史已经能得到可接受表现，最终用 6.4 秒是为了覆盖更长的环境动态，同时仍让 RSSM 反传可训练。

![Real-world depth prediction](../assets/WMP/depth_prediction.png)

![Real-world success rates](../assets/WMP/real_world_success.png)

### 定性结果 / 图片设计

论文的定性证据有两个亮点。第一，t-SNE 显示 recurrent state 在六类地形上形成清晰簇，只在 Slope 和 Climb 上有少量重叠，这从侧面说明 latent state 学到的是任务相关地形结构，而不是单纯的图像外观。第二，真实世界预测图展示了“形状不完全像，但可通行几何对上”的效果，这比逐像素重建更有说服力，因为 locomotion 真正关心的是 traversability。

图示设计整体是合格的，但也有一个问题：Table I 的具体数值在 HTML 版里可读性很差，读者很难直接对比各 terrain 的精确差距，这削弱了部分证据的透明度。

![Outdoor experiments](../assets/WMP/outdoor_snapshots.png)

### 实验设计评价

- **比较是否公平**：作者声明所有方法共享同一环境和奖励函数，基线选择也覆盖了 teacher、student、blind 和双模态消融，整体是公平的。
- **指标是否足够**：return、tracking error、真实成功率、长时预测和户外部署放在一起，证据链比较完整。
- **是否覆盖真实边界**：它已经覆盖了较强的实机场景，但仍以单机 A1、有限地形集合为主，没有系统评估不同相机噪声、极端光照或更大平台迁移。

---

## Conclusion

### 论文自己的结论

论文结论很明确：WMP 证明了世界模型可以成为视觉四足 locomotion 的有效感知接口。通过 world model 提取历史高维感知中的关键信息，WMP 在仿真和真实机器人上都优于先前基线，并取得了 A1 上最强的 traversal performance。

### 论文承认的不足

作者没有大段展开 limitation，但从方法描述里可以读出两个现实约束。第一，world model 并没有被拿来生成 imagined rollouts，说明它的价值主要是表征而不是替代仿真器。第二，作者明确提到未来想混合真实数据训练 world model，这等于承认当前模型仍受仿真到真实视觉差距限制。

### 作者给出的未来方向

作者给了两个直接方向：一是用 simulated + real-world mixed data 训练更真实的 world model；二是把触觉等其他感知形式并入 world model，扩展到更复杂的机器人任务。

---

## AI 锐评

### 这篇论文真正优秀的地方

1. **范式切换是成立的**：它没有把 world model 当成时髦名词，而是真正用它替换了 privileged imitation 里的核心瓶颈。
2. **工程判断很成熟**：作者没有强行做 imagined rollouts，而是承认仿真采样够便宜，把 world model 用在最有价值的地方。
3. **证据链比较闭环**：仿真接近 teacher、真实预测有效、实机成功率更高，这三段证据相互支撑。

### 主要不足

1. **对比仍局限在既有 privileged-learning 范式**：论文没有和更强的端到端视觉 transformer / sequence model 控制器做充分比较。
2. **world model 的可解释性有限**：t-SNE 说明 latent 可分，但没有更细地解释 recurrent state 到底编码了哪些几何与动力学因素。
3. **泛化边界还没打透**：虽然有室外部署，但还不足以证明它对极端照明、传感器脏污、相机外参漂移依然稳。

### Claim-Evidence 对齐

| 论文 claim | 支撑证据 | 是否充分 | 我的判断 |
|------------|----------|----------|----------|
| WMP 比 teacher-student 更接近最优控制 | Table I 中 WMP 与 Teacher 的差距小于 Student 与 Teacher 的差距 | 充分 | 这是全文最扎实的 claim，仿真对比正中靶心 |
| 仿真训练出的 world model 能支持真实控制 | Figure 5 的真实长时预测 + Figure 6 的实机成功率 | 一般到充分 | 对 A1 和文中地形足够有说服力，但平台和环境覆盖面仍有限 |
| latent state 学到了 terrain-aware 表征 | Figure 3 的 t-SNE 可视化 | 一般 | 可视化是辅助证据，不足以单独证明表征语义完整 |

### 一句话评价

> 这篇论文最有价值的地方，不是把四足 locomotion 变成了 Dreamer，而是证明了“world model 作为感知压缩器”比“teacher-student 作为行为蒸馏器”更适合视觉越障控制。

---

## 对我的研究有什么用

### 可以直接借鉴

- 如果你在做 [[Quadrupedal Locomotion]] 或 blind / visual terrain adaptation，这篇最值得搬的是“先学可预测 latent，再让 policy 读 latent”的接口设计。
- 对 [[Sim-to-Real Transfer]] 来说，WMP 的 100 ms 视觉延迟建模和低频 model update 很实用，说明部署约束应该在训练时就显式纳入。
- 如果你的控制器里已经有 [[Asymmetric Actor-Critic]]，WMP 提供了一个自然的升级路径：把 critic 的 privileged input 保留，但把 actor 的视觉入口从 raw image 改成 world-model latent。

### 需要谨慎借鉴

- 它的成功建立在仿真里的深度图质量、terrain curriculum 和 reward design 都比较成熟的前提下；如果你的仿真视觉质量差，world model 很可能先学歪。
- 这套方案更像 perception-for-control，而不是 full MBRL。不要误以为只要加一个 RSSM 就能自动带来样本效率或规划能力提升。

### 可以延伸的问题

- 能不能把 WMP 的 latent 和 DreamWaQ 这类纯 [[Proprioception]] terrain imagination 结合，做“视觉先验 + 接触修正”的双通道地形表征？
- 能不能把触觉、足端力或高度先验并进 latent，提升对 Crawl / Tilt 这类边缘场景的安全性？
- 能不能把 world model 进一步接到 whole-body control 或 foothold planning，而不只做 joint-level locomotion policy？

---

## 关联笔记

### 基于

- [[DreamWaQ]]：同样关注四足 terrain-aware locomotion，但 DreamWaQ 依赖 proprioception latent，WMP 显式加入视觉 world model。
- [[Implicit Terrain Imagination]]：WMP 可以看成把“隐式地形想象”从 blind setting 推到了 vision-based setting。

### 对比

- [[Asymmetric Actor-Critic]]：WMP 仍然保留这个训练框架，但不再依赖 teacher-student imitation。
- [[Scandots]]：论文明确把其表达能力不足当作切入点，尤其针对 Tilt 和 Crawl。

### 相关概念

- [[World Model]]：全文的核心抽象。
- [[Recurrent State-Space Model]]：WMP 的 world model 具体实现。
- [[Partially Observable Markov Decision Process]]：作者形式化问题的方式。
- [[Adversarial Motion Priors]]：用于让 gait 更自然。

---

## 速查卡片

> [!summary] World Model-based Perception for Visual Legged Locomotion
> - **一句话**：用 RSSM world model 压缩历史深度图和 proprioception，再让 PPO policy 读 latent 做视觉四足越障，替代 teacher-student privileged imitation。
> - **为什么重要**：它证明了 world model 在 legged locomotion 里的主要价值可以是“感知表征”，不一定非要做 imagined planning。
> - **最强证据**：仿真里更接近 teacher，实机上能过 85 cm gap、55 cm climb、22 cm crawl。
> - **最大限制**：world model 的语义可解释性和更广泛实机泛化边界还不够清楚。
