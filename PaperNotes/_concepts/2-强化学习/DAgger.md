---
type: concept
aliases: [Dataset Aggregation, imitation learning with online relabeling]
---

# DAgger

## 定义
DAgger 是一种迭代式模仿学习方法，让 student 用自己的动作访问状态分布，再由 teacher 在这些状态上重新标注动作，从而减轻 covariate shift。

## 数学形式
$$
\mathcal{D} \leftarrow \mathcal{D} \cup \{(s_t, \pi^\ast(s_t))\}, \quad \pi \leftarrow \arg\min_\pi \mathbb{E}_{(s,a)\sim \mathcal{D}}[\ell(\pi(s), a)]
$$

## 核心要点
1. 它解决的是“训练时看 teacher 轨迹，部署时走 student 轨迹”之间的数据分布不一致。
2. 适合 student 动作一旦偏掉就会迅速进入新状态分布的任务，比如飞行、驾驶和 parkour。
3. 如果 teacher 标注本身依赖某个会漂移的中间变量，仍然需要额外稳定机制。

## 代表工作
- [[ExtremeParkour]]: 用 DAgger 蒸馏深度 student 的动作，但又额外加入 MTS heading 机制来避免 heading 预测错误导致标签漂移。

## 相关概念
- [[Teacher-Student Learning]]
- [[Regularized Online Adaptation]]
