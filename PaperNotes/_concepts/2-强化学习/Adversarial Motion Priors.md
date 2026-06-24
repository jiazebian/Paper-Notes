---
type: concept
aliases: [AMP]
---

# Adversarial Motion Priors

## 定义
通过判别器区分“参考动作分布”与“策略产生动作分布”，再把判别器输出转成奖励的运动先验学习方法。

## 核心要点
1. 目的通常不是提升任务可达性，而是让运动行为更自然、更协调。
2. 常与强化学习主任务奖励并用，形成 task reward + motion prior reward。
3. 参考分布的质量会直接决定这种奖励是帮助还是束缚策略。

## 代表工作
- [[WMP]]: 在速度跟踪奖励之外加入 AMP-style reward，让越障动作更自然稳定。

## 相关概念
- [[Reinforcement Learning]]
- [[Quadrupedal Locomotion]]

