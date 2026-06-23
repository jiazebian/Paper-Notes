---
title: "DreamWaQ: Learning Robust Quadrupedal Locomotion With Implicit Terrain Imagination via Deep Reinforcement Learning"
method_name: "DreamWaQ"
authors: [I Made Aswin Nahrendra, Byeongho Yu, Hyun Myung]
year: 2023
venue: "ICRA 2023"
tags: [quadrupedal-locomotion, proprioception, terrain-imagination, state-estimation, sim-to-real, reinforcement-learning]
zotero_collection: ""
image_source: local
arxiv_html: https://arxiv.org/abs/2301.10602
created: 2026-06-23
---

# 论文笔记：DreamWaQ: Learning Robust Quadrupedal Locomotion With Implicit Terrain Imagination via Deep Reinforcement Learning

## 元信息

| 项目 | 内容 |
|------|------|
| 题目 | DreamWaQ: Learning Robust Quadrupedal Locomotion With Implicit Terrain Imagination via Deep Reinforcement Learning |
| 方法/系统名 | DreamWaQ |
| 作者 | I Made Aswin Nahrendra, Byeongho Yu, Hyun Myung |
| 机构 | KAIST |
| 年份 | 2023 |
| 发表位置 | ICRA 2023 |
| 链接 | [arXiv](https://arxiv.org/abs/2301.10602) / [PDF](https://arxiv.org/pdf/2301.10602) / [Project](https://sites.google.com/view/dreamwaq) / [Code](https://github.com/Manaro-Alpha/DreamWaQ) |
| 相关方向 | quadrupedal-locomotion |

---

## 讲解摘要

DreamWaQ 研究的是“只靠本体感觉，四足机器人能不能学会在复杂地形上稳定走很远”。作者没有显式做世界模型，而是让策略在训练中隐式学会“想象”地形属性：一边用历史 proprioception 估计身体速度和隐变量上下文，一边让 critic 看到 privileged state 来拉动 policy 学到更稳的动作。结果是在 Unitree A1 上实现了对崎岖户外地形、楼梯、坡地的零样本实机行走。

核心贡献：

1. **问题定义/切入点**：把 blind locomotion 的难点从“缺视觉”转成“如何仅靠 proprioception 形成地形表征”。
2. **方法设计**：提出 [[Asymmetric Actor-Critic]] + [[Context-Aided Estimator Network]]，并用 [[Adaptive Bootstrapping]] 稳定训练。
3. **实验结论**：在 command tracking、抗扰动、真实户外长距离行走上都优于对比方法。
4. **可借鉴点**：对 `go2_moe_cts` 很像“学生策略 + 隐式地形上下文 + 预测未来状态”的可落地版本。

---

## 为什么要做这件事

### Introduction 里的问题动机

作者认为，传统模型控制依赖复杂状态估计和手工调参，而视觉/激光等外感知虽然能帮规划，但在雨、暗光、遮挡、泥地等场景并不可靠。纯 proprioception 又常常只能在有限场景里证明有效，缺少长距离、真实户外、复杂地形的稳定验证。

### Related Work 里的历史脉络

相关工作大致分三类：带外感知的 perceptive locomotion、只用 proprioception 的鲁棒 locomotion、以及 teacher-student / estimator 辅助的策略学习。前两类要么依赖重感知，要么泛化和长时程能力不足；第三类能提速训练，但如果估计器不稳，策略会被早期噪声拖垮。

### 本文要填的 gap

- Gap 1: 纯 proprioception 下难以同时学到身体状态和地形上下文。
- Gap 2: teacher-student 或 estimator 辅助训练容易被早期噪声污染。
- Gap 3: 许多方法停留在仿真或短距离验证，缺少真实户外长程鲁棒性。

### 作者的核心假设

如果 policy 能从历史 proprioception 中恢复出“地形相关隐变量”，再让 critic 看到 privileged state 做对齐，那么 policy 就能学出接近有地图/有视觉系统的鲁棒性；但前提是估计器必须足够稳，否则 bootstrapping 会反噬训练。

---

## 方法与推理过程

### 符号与变量约定

论文把环境建模成 POMDP。$o_t$ 是当前 proprioceptive observation，$o_t^H$ 是长度为 $H$ 的历史窗口；$s_t$ 是 privileged state；$a_t$ 是 12 维关节目标偏移；$v_t$ 是身体速度；$z_t$ 是 latent context；$d_t$ 和 $h_t$ 分别代表扰动和地形高度图。Policy 用 $o_t^H, v_t, z_t$ 输出动作，critic 用 $s_t$ 学 value。

### 关键算法结构图解读

![DreamWaQ overview](../assets/DreamWaQ/page-1.png)

- **图中数据流**：历史 proprioception 进入 CENet，输出速度估计 $v_t$ 和上下文 $z_t$；actor 结合它们输出动作 $a_t$；critic 训练时使用 privileged state 提供更强监督。
- **每个模块的作用**：actor 负责部署时可用的策略；critic 负责训练时提供“看得更多”的价值估计；CENet 负责把历史感觉压成可用的状态和地形表征。
- **为什么这个结构适合本文任务**：blind locomotion 不能直接看地形，只能从运动反馈反推环境，因而最关键的能力是“从过去推未来”和“从局部推上下文”。

### 方法总览

DreamWaQ 不是显式预测世界状态的 world model，而是把“预测身体速度 + 重建下一时刻观测 + 学 latent context”合并进一个共享编码器里。policy 直接输出关节角目标，由 PD 控制器执行；训练时用 PPO 和域随机化，把策略逼到更强的地形泛化。

### 推理链

1. **问题约束**：机器人看不到地形，只能靠 proprioception 反推当前环境。
2. **设计选择**：用 asymmetric actor-critic 让 critic 看到 privileged state，同时让 actor 只用历史 proprioception。
3. **为什么这样设计**：critic 提供更强训练信号，actor 学到从部分观测中“补全”地形线索的能力。
4. **与已有方法的区别**：相比纯 student-teacher，DreamWaQ 不是简单模仿动作，而是联合估计速度和上下文，并显式预测 next observation。
5. **可能的代价**：训练和系统结构更复杂，且仍然依赖接触后才能修正对障碍的理解。

### 核心模块

#### 模块 1：[[Asymmetric Actor-Critic]]

- **解决的问题**：训练阶段需要更强监督，部署阶段又只能用 proprioception。
- **输入/输出**：actor 输入 $o_t^H, v_t, z_t$，critic 输入 $s_t$。
- **内部逻辑**：critic 用 privileged state 学 value；actor 在更弱输入下学到接近的行为。
- **为什么可能有效**：训练时信息不对称，能把“看得见的知识”压到“看不见的策略”里。
- **可能失败场景**：privileged 信息与实际部署差异太大时，actor 学到的表征会漂移。

#### 模块 2：[[Context-Aided Estimator Network]]

- **解决的问题**：只估身体速度不够，还要把环境上下文编码出来。
- **输入/输出**：输入历史观测 $o_t^H$，输出速度 $\tilde v_t$ 和上下文 $z_t$。
- **内部逻辑**：共享 encoder，两个 head；一个做速度回归，一个做 next observation reconstruction。
- **为什么可能有效**：重建下一步观测迫使编码器学习时间动力学和 terrain cues。
- **可能失败场景**：历史窗口太短或 terrain 变化太剧烈时，latent 会欠表达。

#### 模块 3：[[Adaptive Bootstrapping]]

- **解决的问题**：早期 estimator 噪声大，直接 bootstrapping 会伤 policy。
- **输入/输出**：输入多环境 episodic reward 的 CV，输出 bootstrapping 概率。
- **内部逻辑**：$p_{boot}=1-\tanh(CV(R))$；reward 越稳定，越敢用 estimator。
- **为什么可能有效**：把“何时信估计器”变成训练内的自适应门控。
- **可能失败场景**：reward 稳定但估计器仍偏时，会过早放大错误。

### 关键公式或算法

#### CENet loss

$$
L_{CE}=L_{est}+L_{VAE}
$$

- **这一步在方法链条中的位置**：它是 CENet 的核心训练目标。
- **符号含义**：$L_{est}$ 监督速度估计，$L_{VAE}$ 约束 latent context 和下一步观测重建。
- **直觉解释**：让编码器既要“猜自己怎么动”，也要“猜环境下一步会怎么变”。

---

## 结果展示

### 关键图表解读

![CENet and reward](../assets/DreamWaQ/page-3.png)

这页图最重要的是两件事：一是 CENet 的双头共享编码器，二是 reward 里额外加入了 power distribution，说明作者不只关心走得动，也关心长时间运行的热稳定性。

### 主结果

| 设置/方法 | 指标 | 结果 | 说明 |
|-----------|------|------|------|
| Baseline | survival rate | 20.51% | 最容易在扰动下倒下 |
| EstimatorNet | max push | 0.871 m/s | 有估计器但缺上下文 |
| DreamWaQ w/ AdaBoot | survival rate | 95.23% | 最稳的完整版本 |

这些结果支持了一个明确 claim：不是单纯加 estimator 就够了，关键是“上下文估计 + 自适应 bootstrapping + asymmetric training”一起起作用。

### 消融实验

- **去掉 AdaBoot**：鲁棒性下降，说明训练早期的 bootstrapping 噪声确实会伤策略。
- **只做速度估计**：估计误差更大，说明 terrain context 对 body state estimation 有帮助。

### 定性结果 / 图片设计

![Real-world reflex and trajectory](../assets/DreamWaQ/page-6.png)

- **图在讲什么**：上半部分是踩空、打滑时的 foot reflex；下半部分是户外两条长路径轨迹。
- **图如何服务论文叙事**：它把“能在仿真里跑”升级成“能在真实复杂地形上持续走”。
- **图示设计评价**：图例和时间轴清楚，但证据主要仍是案例型展示，不是大规模实地统计。

### 实验设计评价

- **比较是否公平**：基线对齐了网络和随机种子，比较基本可信。
- **指标是否足够**：command tracking、push robustness、长距离轨迹组合起来比较完整。
- **是否覆盖真实边界**：覆盖了户外和湿滑地形，但高台阶这类“要先看见再走”的场景仍未解决。

---

## Conclusion

### 论文自己的结论

DreamWaQ 证明了仅用 proprioception 的四足策略也能在复杂户外地形上实现较强鲁棒性，并且能零样本迁移到真实机器人。

### 论文承认的不足

作者明确承认，当前方法必须先通过腿部接触感知障碍，因而对高台阶、需要提前规划的结构性障碍仍然不够好。

### 作者给出的未来方向

未来要把 exteroception 融入 locomotion system，提前做 gait planning，而不是等撞到障碍后再修正。

---

## AI 锐评

### 这篇论文真正优秀的地方

1. **问题 framing**：不是泛泛做“更强 RL”，而是聚焦 blind locomotion 的信息瓶颈。
2. **方法闭环**：CENet、asymmetric training、AdaBoot 三者逻辑是连起来的，不是拼装。
3. **实机证据**：户外长距离和湿滑场景让 claim 更可信。

### 主要不足

1. **仍是接触后适应**：对需要提前规避的障碍不够。
2. **world model 成分偏隐式**：更像 latent estimation，而不是显式可控的预测模型。
3. **定量边界有限**：缺少更大规模、更多机器人平台的系统性测试。

### Claim-Evidence 对齐

| 论文 claim | 支撑证据 | 是否充分 | 我的判断 |
|------------|----------|----------|----------|
| 只靠 proprioception 也能鲁棒走复杂地形 | Fig. 6, Fig. 7 | 充分 | 实机证据强 |
| CENet 优于纯 estimator | Fig. 5 | 充分 | 机制上合理 |
| AdaBoot 提升鲁棒性 | Table III | 充分 | 结果一致 |

### 一句话评价

这篇是“blind quadruped locomotion 里非常像样的中间件”：不是最终 world model，但已经把“预测下一步状态”这条线走通了。

---

## 对我的研究有什么用

### 可以直接借鉴

- `go2_moe_cts` 可以直接参考它的 [[Asymmetric Actor-Critic]] 训练范式。
- 可以把历史 proprioception encoder 改成“速度估计 + 下一状态预测 + latent context”三头结构。
- [[Adaptive Bootstrapping]] 很适合处理 teacher/student 早期噪声。

### 需要谨慎借鉴

- 它依赖接触后的反馈修正，不适合直接解决“必须提前避障”的任务。
- latent context 是隐式的，解释性和可控性都不强。

### 可以延伸的问题

- 把 CENet 改成真正的短时世界模型，预测未来 $k$ 步 proprioception / contact / terrain latent。
- 把 DreamWaQ 的结构和 [[Mixture-of-Experts]] 结合，按地形模式切换子策略。

---

## 关联笔记

### 基于

- [[Quadrupedal Locomotion]]：典型四足运动控制问题。
- [[Proprioception]]：本文唯一部署可用的输入来源。
- [[Reinforcement Learning]]：PPO 训练框架。
- [[Sim-to-Real Transfer]]：核心落地目标。

### 对比

- [[Teacher-Student Learning]]：DreamWaQ 不只是模仿动作，而是联合估计状态与上下文。
- [[Domain Randomization]]：用于提升泛化，但不是本文唯一创新点。

### 相关概念

- [[Asymmetric Actor-Critic]]：训练/部署信息不对称。
- [[Context-Aided Estimator Network]]：核心估计器结构。
- [[Adaptive Bootstrapping]]：避免早期噪声损坏训练。
- [[Implicit Terrain Imagination]]：本文最关键的思想表达。

---

## 速查卡片

> [!summary] DreamWaQ
> 只靠 proprioception 的四足 locomotion；用 asymmetric actor-critic + CENet 让策略隐式学到 terrain context，并用 AdaBoot 稳住训练。

