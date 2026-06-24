---
type: concept
aliases: [student-teacher learning]
---

# Teacher-Student Learning

## 定义
先用信息更充分的 teacher 学策略，再让 student 在受限输入下模仿或蒸馏 teacher 行为的训练范式。

## 核心要点
1. 常用于 sim-to-real 与部分可观测任务。
2. 优点是 student 部署简单。
3. 局限是 student 常被 teacher 上界限制，且易受蒸馏噪声影响。

## 代表工作
- [[DreamWaQ]]: 作为对比思路出现，但本文更强调 asymmetric actor-critic 与联合估计。
- [[ExtremeParkour]]: 不只蒸馏动作，还蒸馏 obstacle-conditioned heading，是 teacher-student 在 parkour 场景下的强化版本。

## 相关概念
- [[Asymmetric Actor-Critic]]
- [[Adaptive Bootstrapping]]
