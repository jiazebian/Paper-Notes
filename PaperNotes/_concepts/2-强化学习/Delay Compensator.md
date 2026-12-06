---
type: concept
aliases: [延迟补偿器, Observation Compensator]
---

# Delay Compensator

## 定义
从带延迟的观测及其历史、动作和延迟标记中估计当前无延迟观测的序列预测模型。

## 核心要点
1. 可用 GRU、Transformer 等时序模型实现。
2. 连续特征通常用 MSE，离散特征通常用交叉熵监督。
3. 在策略在线更新时同步训练以适应数据分布变化。

## 代表工作
- [[PaperNotes/Multi_Agent_RL/RDC|RDC]]: 用 Flash 与 Echo 两种模式重建实体级异步延迟观测。
- [[PaperNotes/Multi_Agent_RL/GLIDE|GLIDE]]：以 timely replay 与合成 mask 学动作条件 latent completion，默认只生成当前缺失块；Sec. 4、Appendix B–C，具体机制见下述补充。

## 输入与输出

一般输入是已到达观测、过去动作、可用时间标记与历史上下文；输出可以是当前观测估计或供策略使用的潜表示。RDC 的实体级观测重建与 GLIDE 的完整局部观测潜空间补偿接口不同，不能直接混用可见信息假设。

## 工作机制

先按生成时间组织历史并标出缺失，再通过历史预测当前信息，最后交给策略选动作。直接预测可以一次回归目标，递推预测则以前级估计作后级条件。GLIDE 先用 masked causal tokenizer 编历史，只对最近 h 个位置从噪声生成，避免显式补全所有旧缺失位置；这不意味着真实历史已经恢复。

## 数学形式与训练信号

$$
\hat z_{i,t}\sim q_\theta(\cdot\mid c_{i,t}),\qquad
a_{i,t}\sim\pi_i(\cdot\mid c_{i,t},\tilde z_{i,t}).
$$

GLIDE 的训练以 detached 完整编码为预测标签，原观测为重建标签，团队奖励提供 TD；历史条件和前级生成停止梯度。推理固定参数，根据到达信息更新缓存和生成当前 latent，不使用未到观测真值，不进行在线训练。

## 变体与区别

补偿原始状态、观测或潜表示是不同接口；一步直达、按时序递推与少量近期 latent completion 的成本也不同。补偿可以与 CTDE 结合，但集中训练可见真值不等于分散执行仍能看到真值。

## 假设与失效边界

局部历史需包含足够预测信息，无法恢复与历史独立的随机事件。误差可沿递推积累，模型也可能对训练外动力学和缺失模式失效。GLIDE 额外依赖时间戳、有限 cap 与及时 legal-action mask；动作是否稳定还取决于 Q margin，而非仅重建误差。

## 相关概念
- [[Flash Compensation]]
- [[Echo Compensation]]
- [[Observation Delay]]
