---
type: concept
aliases: [DR]
---

# Domain Randomization

## 定义
在仿真训练中随机化动力学、传感器和环境参数，以提升策略跨域泛化能力。

## 核心要点
1. 通过参数扰动缩小 sim-real gap。
2. 常随机化摩擦、质量、时延、执行器强度等。
3. 不是充分条件，通常还需要更强状态表征或鲁棒策略。

## 代表工作
- [[DreamWaQ]]: 随机化 payload、摩擦、COM shift、system delay 等。

## 相关概念
- [[Sim-to-Real Transfer]]
- [[Reinforcement Learning]]

