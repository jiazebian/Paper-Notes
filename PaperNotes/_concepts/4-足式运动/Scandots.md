---
type: concept
aliases: [terrain scandots, 地形采样点]
---

# Scandots

## 定义
在机器人周围或身体附近采样得到的一组稀疏地形高度点，常作为仿真中的 privileged terrain representation。

## 核心要点
1. 优点是低维、易用于 teacher policy 训练。
2. 缺点是空间分辨率有限，且难表达离地障碍、精细边界或狭窄缝隙。
3. 很多视觉 locomotion 工作把它当 teacher 的特权输入，但 student 部署时无法直接获得。

## 代表工作
- [[WMP]]: 论文用 Scandots 的表达瓶颈来论证 teacher-student privileged learning 的局限。
- [[ExtremeParkour]]: 用 Scandots 作为 phase 1 teacher 的特权地形表示，再蒸馏到真实可部署的深度图输入。

## 相关概念
- [[Asymmetric Actor-Critic]]
- [[Quadrupedal Locomotion]]
