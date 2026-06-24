---
type: concept
aliases: [本体感觉]
---

# Proprioception

## 定义
机器人通过 IMU、关节编码器、力觉等内部传感器获得自身状态信息的感知方式。

## 核心要点
1. 相比视觉更轻、更稳、更低延迟。
2. 缺点是对远处障碍没有先验感知。
3. blind locomotion 高度依赖时序 proprioception。

## 代表工作
- [[DreamWaQ]]: 仅用 proprioception 部署到实机。
- [[ExtremeParkour]]: 把 proprioception 和深度图结合，用于极限跳跃与 heading 预测场景下的端到端控制。

## 相关概念
- [[Quadrupedal Locomotion]]
- [[Implicit Terrain Imagination]]
