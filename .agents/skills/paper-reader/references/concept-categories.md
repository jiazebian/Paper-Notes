# 概念自动归类规则

概念库位置：`{CONCEPTS_PATH}`

先用 `ls {CONCEPTS_PATH}` 查看已有子目录，再按下表分类：

| 子目录 | 归类标准 | 示例 |
|--------|----------|------|
| `1-生成模型` | 扩散模型、GAN、VAE、Flow、生成相关方法 | DMD, DPM-Solver, SDE, NFE, Score Distillation |
| `2-强化学习` | RL 算法、策略优化、值函数、reward | Actor-Critic, PPO, MBRL, CRL, DrQv2, DAPG |
| `3-机器人策略` | 操作策略、抓取、灵巧手、模仿学习、VLA | HOI, DexRep, UniDexGrasp, Diffusion Policy |
| `4-足式运动` | 四足、双足、locomotion | CPG, Raibert Controller |
| `5-导航与定位` | SLAM、路径规划、导航 | NAVSIM, VPR |
| `6-3D视觉` | NeRF、3DGS、点云、深度估计、立体视觉 | Epipolar Geometry, 4DGS |
| `7-规划与控制` | 控制理论、优化器、MPC、PID | PID, SMC, ILC, OSQP, CVXPY, SNOPT |
| `8-仿真器` | 仿真平台、物理引擎 | IsaacLab, MuJoCo |
| `9-无人机` | UAV、飞行控制 | PX4 |
| `10-数据集` | 数据集、benchmark | ImageNet, YCB, BridgeV2, FFHQ |
| `11-深度学习基础` | 通用 DL 技术、架构组件、训练技巧 | GMM, EMA, MoE, GAT, Transformer, Teacher Forcing |
| `12-物理仿真` | 物理模型、生物力学仿真 | OpenSim, SCONE, FEM |
| `13-机器人硬件` | 传感器、执行器、机器人平台 | Tendon Drive, Tactile Sensor |
| `14-安全与鲁棒性` | 对抗攻击、安全约束 | CBF, Adversarial |
| `15-网页智能体` | 网页操作、浏览器自动化 | WebAgent |
| `16-人体动作` | 人体姿态、动作生成、动捕 | ViTPose, SMPL, Motion Capture |
| `0-uncategorized` | **仅在完全无法判断时**才用，应尽量避免 | — |

## 概念笔记模板

概念笔记按类型控制深度。数据集、软件和通用名词可以使用简版；论文中的预测器、
补偿器、critic、teacher、adapter、memory、planner 等机制型概念必须使用下方完整模板。
主论文笔记仍需解释该组件，不能只放一个链接让读者跳转。

```markdown
---
type: concept
aliases: [中文别名, 英文别名]
---

# 概念名称

## 定义
{一句话定义，并指出它解决什么问题}

## 输入与输出
- **输入**: {来源、时间语义、状态/张量粒度}
- **输出**: {语义、形状或下游消费者}

## 工作机制
1. {计算步骤 1}
2. {计算步骤 2}
3. {与前后模块的连接}

## 数学形式与训练信号

$$
{公式；没有统一公式时明确写“该概念没有唯一数学形式”}
$$

- **监督/目标**: {标签、损失或教师信号}
- **推理行为**: {是否自回归、是否保留、计算代价}

## 核心要点
1. ...
2. ...

## 变体与区别
- {变体 A 与变体 B 的机制差异}
- {与相近概念的区别}

## 假设与失效边界
- {依赖的观测、独立性、分布或算力假设}
- {误差如何传播到下游}

## 代表工作
- [[Paper1]]: {本文中的具体实现，以及 Sec./Fig./Eq. 证据锚点}
- [[Paper2]]: ...

## 相关概念
- [[相关概念1]]
- [[相关概念2]]
```
