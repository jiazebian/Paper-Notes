---
title: "DreamWaQ: Learning Robust Quadrupedal Locomotion With Implicit Terrain Imagination via Deep Reinforcement Learning"
method_name: "DreamWaQ"
authors: [I Made Aswin Nahrendra, Byeongho Yu, Hyun Myung]
year: 2023
venue: "ICRA 2023"
tags: [quadrupedal-locomotion, proprioception, sim-to-real, reinforcement-learning, terrain-adaptation, robustness]
zotero_collection: ""
image_source: local
paper_url: https://ieeexplore.ieee.org/document/10161144/
created: 2026-06-23
---

# 论文笔记：DreamWaQ: Learning Robust Quadrupedal Locomotion With Implicit Terrain Imagination via Deep Reinforcement Learning

> 正式发表：IEEE ICRA 2023，2023-05-29 至 2023-06-02

## 元信息

| 项目     | 内容                                                                                                                                                                                         |
| ------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| 题目     | DreamWaQ: Learning Robust Quadrupedal Locomotion With Implicit Terrain Imagination via Deep Reinforcement Learning                                                                         |
| 方法/系统名 | DreamWaQ                                                                                                                                                                                   |
| 作者     | I Made Aswin Nahrendra, Byeongho Yu, Hyun Myung                                                                                                                                            |
| 机构     | KAIST                                                                                                                                                                                      |
| 年份     | 2023                                                                                                                                                                                       |
| 发表位置   | IEEE International Conference on Robotics and Automation (ICRA 2023), 2023-05-29 至 2023-06-02                                                                                              |
| 链接     | [IEEE Xplore](https://ieeexplore.ieee.org/document/10161144/) / [DOI](https://doi.org/10.1109/ICRA48891.2023.10161144) / [Project](https://sites.google.com/view/dreamwaq) / [Code](https://github.com/Manaro-Alpha/DreamWaQ) |
| 相关方向   | quadrupedal-locomotion                                                                                                                                                                     |

---

## 讲解摘要

DreamWaQ 想解决的是：四足机器人在看不见地形的情况下，能不能只靠 [[Proprioception]] 学会在复杂户外地形上稳定走很远。作者没有做显式地图或视觉感知，而是让策略从历史本体感觉里“隐式想象”地形，把速度估计、上下文表征和强化学习绑在一起训练，最后在 Unitree A1 上实现了崎岖地形、楼梯和坡地的零样本实机行走。

核心贡献：

1. **问题切入点**：把 blind locomotion 的难点定义为“如何从 proprioception 恢复地形上下文”。
2. **方法设计**：提出 [[Asymmetric Actor-Critic]] + [[Context-Aided Estimator Network]] + [[Adaptive Bootstrapping]]。
3. **实验结论**：在 command tracking、抗扰动和真实户外长距离行走上都优于对比方法。
4. **可借鉴点**：适合借鉴到 quadruped / sim-to-real / blind locomotion 里的学生策略训练。

---

## 为什么要做这件事

### Introduction 里的问题动机

传统四足控制依赖状态估计、轨迹优化和手工调参；外感知虽然能帮规划，但在雨、暗光、遮挡、泥地等场景并不稳定。作者认为，纯 proprioception 方法虽然更轻，但很少真正证明自己能在长距离、真实户外、复杂地形下持续工作。

### Related Work 里的历史脉络

相关工作大致分三类：带视觉/激光的 perceptive locomotion、只用 proprioception 的鲁棒 locomotion，以及 teacher-student / estimator 辅助训练。前两类要么感知成本高，要么泛化不足；第三类能提速训练，但早期估计噪声容易把策略带偏。

### 本文要填的 gap

- Gap 1: 纯 proprioception 很难同时恢复身体状态和地形上下文。
- Gap 2: 估计器辅助训练容易被早期噪声污染。
- Gap 3: 很多方法停留在仿真或短距离验证，缺少长程实机证据。

### 作者的核心假设

如果 policy 能从历史 proprioception 里学到隐式 terrain context，再让 critic 看到 privileged state 拉动训练，那么策略就能学到接近“有地图”的鲁棒性；但前提是 estimator 足够稳。

---

## 方法与推理过程

### 符号与变量约定

论文把任务写成[[Partially Observable Markov Decision Process]]。$o_t^H$ 是历史 proprioceptive observations，$o_t$ 是当前观测，$s_t$ 是 privileged observations，$a_t$ 是动作，$v_t$ 是身体速度，$z_t$ 是 terrain context latent。actor 只用部署时可得信息，critic 训练时可看更多。

### 关键算法结构图解读

![DreamWaQ overview|585](../assets/DreamWaQ/overview-crop.png)

- **图中数据流**：历史 proprioception 进入 CENet，输出速度估计和 context latent；actor 用它们输出动作；critic 用 privileged state 学 value。
- **每个模块的作用**：actor 负责部署，critic 负责训练，CENet 负责把时序感觉压成可用状态。
- **为什么适合本文任务**：blind locomotion 不能直接看地形，只能从过去的接触和姿态里反推环境。

### 方法总览

DreamWaQ 不是显式 world model，而是把“估计身体速度 + 重建下一观测 + 学 latent context”合成一个共享编码器。训练时用 PPO 和域随机化，部署时只保留 proprioception 路径。

### 推理链

1. **问题约束**：机器人看不到地形，只能靠 proprioception 推断当前环境。
2. **设计选择**：用 asymmetric actor-critic，让 critic 看 privileged state，让 actor 只看弱观测。
3. **为什么这样设计**：更强的训练信号能逼策略学会补全缺失信息。
4. **与已有方法的区别**：不是只模仿动作，而是联合估计速度和上下文。
5. **可能的代价**：结构更复杂，且仍然是接触后修正，不是提前避障。

### 核心模块

#### 模块 1：[[Asymmetric Actor-Critic]]

- **解决的问题**：训练和部署信息不对称。
- **输入/输出**：actor 输入 $o_t^H, \hat v_t, z_t$，critic 输入 $s_t$。
- **内部逻辑**：critic 用 privileged state 学 value，actor 学会在更弱输入下行动。
- **为什么可能有效**：把“看得见的知识”压到“看不见的策略”里。
- **可能失败场景**：privileged state 和真实部署差异过大时会漂移。

#### 模块 2：[[Context-Aided Estimator Network]]

- **解决的问题**：只估速度不够，还要学 terrain context。
- **输入/输出**：输入历史观测 $o_t^H$，输出 $\tilde v_t$ 和 $z_t$。
- **内部逻辑**：共享 encoder + body velocity head + next-observation decoder。
- **为什么可能有效**：重建下一步观测会逼 encoder 学时序动力学和地形线索。
- **可能失败场景**：历史窗口太短或地形变化太剧烈时 latent 不够。

#### 模块 3：[[Adaptive Bootstrapping]]

- **解决的问题**：早期 estimator 噪声大，直接 bootstrapping 会伤 policy。
- **输入/输出**：输入 episodic reward 的 CV，输出 bootstrapping 概率。
- **内部逻辑**：$p_{boot} = 1 - \tanh(CV(R))$，reward 越稳定越敢 bootstrap。
- **为什么可能有效**：把“何时信估计器”做成训练内的自适应门控。
- **可能失败场景**：reward 稳定但 estimator 仍偏时，会过早放大错误。

### 关键公式或算法

#### CENet loss

$$
L_{CE} = L_{est} + L_{VAE}
$$

- **这一步在方法链条中的位置**：CENet 的核心训练目标。
- **符号含义**：$L_{est}$ 是速度回归损失，$L_{VAE}$ 是重建与 KL 约束。
- **直觉解释**：既要猜“自己怎么动”，也要猜“下一时刻会看到什么”。

#### 速度估计与重建

$$
L_{est} = MSE(\tilde v_t, v_t)
$$

$$
L_{VAE} = MSE(\tilde o_{t+1}, o_{t+1}) + \beta D_{KL}(q(z_t|o_t^H)\|p(z_t))
$$

#### AdaBoot

$$
p_{boot} = 1 - \tanh(CV(R))
$$

---

## 结果展示

### 关键图表解读

![CENet architecture|697](../assets/DreamWaQ/cenet-crop.png)

这页最关键的是两件事：CENet 的双头共享编码器，以及 reward 里加入 power distribution，说明作者不只关心能走，还关心长期热稳定性。

### 主结果

| 方法 | Max push (m/s) | Survival rate (%) |
|------|------:|------:|
| Baseline | 0.511 ± 0.053 | 20.51 ± 6.44 |
| AdaptationNet | 0.714 ± 0.096 | 82.37 ± 2.49 |
| EstimatorNet | 0.871 ± 0.124 | 80.92 ± 5.73 |
| DreamWaQ w/o AdaBoot | 1.015 ± 0.121 | 90.71 ± 1.25 |
| DreamWaQ w/ AdaBoot | 1.121 ± 0.164 | 95.23 ± 1.61 |

![Robustness table](../assets/DreamWaQ/robustness-table-crop.png)

**结果说明了什么**：完整 DreamWaQ 在抗扰动和存活率上最好，说明不是单靠 estimator 就够，而是上下文估计 + asymmetric training + AdaBoot 一起起作用。

### 消融实验

- **去掉 AdaBoot**：鲁棒性下降，说明早期 bootstrapping 噪声确实会伤策略。
- **只做速度估计**：估计误差更大，说明 terrain context 对 body state estimation 有帮助。

### 定性结果 / 图片设计

![Foot reflex](../assets/DreamWaQ/reflex-crop.png)

![Outdoor trajectory](../assets/DreamWaQ/outdoor-trajectory-crop.png)

- **图在讲什么**：第一张图展示踩空、打滑时的 foot reflex；第二张图展示两条户外长距离轨迹。
- **图如何服务论文叙事**：把“仿真能跑”提升成“真实复杂地形能持续走”。
- **图示设计评价**：证据直观，但仍偏案例式展示。

### 实验设计评价

- **比较是否公平**：baseline 对齐了网络和随机种子，比较基本可信。
- **指标是否足够**：command tracking、push robustness、长距离轨迹组合起来比较完整。
- **是否覆盖真实边界**：覆盖了户外和湿滑地形，但高台阶这类先验规划问题仍未解决。

---

## Conclusion

### 论文自己的结论

DreamWaQ 证明了只靠 proprioception 也能在复杂户外地形上实现较强鲁棒性，并能零样本迁移到真实四足机器人。

### 论文承认的不足

作者明确承认它仍然依赖接触后修正，面对高台阶等需要提前规划的结构性障碍还不够。

### 作者给出的未来方向

把 exteroception 融入 locomotion system，做更好的 gait planning 和 obstacle anticipation。

---

## AI 锐评

### 这篇论文真正优秀的地方

1. **问题 framing 清楚**：不是泛泛做 RL，而是聚焦 blind locomotion 的信息瓶颈。
2. **方法闭环**：CENet、asymmetric training、AdaBoot 逻辑连贯。
3. **实机证据强**：户外长距离和湿滑场景让 claim 更可信。

### 主要不足

1. **仍是接触后适应**：对必须提前避障的任务不够。
2. **latent 解释性弱**：terrain context 是隐式的，可控性有限。
3. **测试边界有限**：缺少更多平台和更大规模的系统性验证。

### Claim-Evidence 对齐

| 论文 claim | 支撑证据 | 是否充分 | 我的判断 |
|------------|----------|----------|----------|
| 只靠 proprioception 也能鲁棒走复杂地形 | Fig. 6, Fig. 7 | 充分 | 实机证据强 |
| CENet 优于纯 estimator | Fig. 5 | 充分 | 机制上合理 |
| AdaBoot 提升鲁棒性 | Table III | 充分 | 结果一致 |

### 一句话评价

> 这是一篇把 blind quadruped locomotion 的“估计-控制-鲁棒性”闭环做得很完整的工作。

---

## 对我的研究有什么用

### 可以直接借鉴

- [[Asymmetric Actor-Critic]] 很适合四足 sim-to-real 训练。
- 历史 proprioception + velocity estimation + latent context 的结构可以直接改到学生策略里。
- [[Adaptive Bootstrapping]] 适合处理 early-stage teacher / estimator 噪声。

### 需要谨慎借鉴

- 它依赖接触后的反馈修正，不适合直接解决“必须提前避障”的任务。
- latent context 是隐式的，解释性和可控性都不强。

### 可以延伸的问题

- 把 CENet 改成短时 world model，预测未来 $k$ 步 proprioception / contact / terrain latent。
- 和 [[Mixture-of-Experts]] 结合，按地形模式切换子策略。

---

## 关联笔记

### 基于

- [[Quadrupedal Locomotion]]：典型四足运动控制问题。
- [[Proprioception]]：本文唯一部署可用的输入来源。

### 对比

- [[Sim-to-Real Transfer]]：DreamWaQ 的核心卖点之一。
- [[Teacher-Student Learning]]：与其训练范式接近。

### 相关概念

- [[Implicit Terrain Imagination]]：本文标题里的核心概念，对应一张术语概念卡片，不是另一篇论文。
- [[Asymmetric Actor-Critic]]：训练时给 critic 更强观测。
- [[Context-Aided Estimator Network]]：共同学习速度和地形上下文。
- [[Adaptive Bootstrapping]]：用 reward 稳定性调 bootstrapping 概率。

---

## 速查卡片

> [!summary] DreamWaQ
> 只用 proprioception 学四足机器人在复杂地形上的鲁棒行走；关键是 CENet + asymmetric actor-critic + AdaBoot。
