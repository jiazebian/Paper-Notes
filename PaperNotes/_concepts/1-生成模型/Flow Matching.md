---
type: concept
aliases: [流匹配]
---

# Flow Matching

## 定义
训练模型学习从简单分布流向数据分布的速度场，用来生成连续样本。

## 数学形式
$$
\mathcal{L}_{flow}=\mathbb{E}\left[\|v_\theta(x_t,t,c)-u_t\|_2^2\right]
$$

## 核心要点
1. 可以生成连续动作序列。
2. 推理通常比逐步自回归动作更适合实时控制。
3. 在机器人策略里常作为动作专家。

## 代表工作
- [[PaperNotes/Embodied_AI/Pi05|Pi05]]: 后训练阶段使用 flow matching action expert。
- [[PaperNotes/Multi_Agent_RL/GLIDE|GLIDE]]：Sec. 4.1、Eq. 13–15、Appendix B.2 使用干净终点 F 参数化条件流，在潜空间补偿延迟观测；不是生成动作本身。默认 K=2，单块采样后另一次 signal=1 特征读取。

## 输入与输出

输入为简单噪声分布中的样本、连续时间或插值信号，以及可选条件上下文。输出可以是瞬时速度，也可以是用于换算速度的终点预测。生成结果的语义由任务决定，GLIDE 的结果是当前局部观测的潜块，而不是动作或完整世界状态。

## 工作机制

选定从简单分布到目标分布的概率路径，随机抽插值时刻训练局部预测。推理从噪声出发数值积分所学向量场。GLIDE 用线性 noise-to-data 路径及 endpoint predictor F，按固定历史条件做少步 Euler 更新；这与直接回归 velocity 的参数化不同，不能把所有实现的训练权重视为完全相同。

## 数学形式与训练信号

$$
z_\alpha=(1-\alpha)z^{\rm noise}+\alpha z,
\qquad v_\theta=\frac{F(z_\alpha,\alpha,c)-z_\alpha}{1-\alpha}.
$$

GLIDE 的 endpoint MSE 监督 F 预测干净潜块，sample MSE 监督有限步样本，标签从完整 encoder 停梯度。数值积分网格不取 α=1 的奇点；最后一次更新直接返回 endpoint，再在 signal=1 读取动作特征。原有速度匹配公式保留，二者是不同参数化/加权选择。

## 变体与区别

可直接预测速度或通过干净终点转换速度；可使用不同概率路径、条件与求解器。相较离散扩散过程，flow 采用连续运输视角，但实际吞吐取决于步数、网络和硬件，不能仅凭名称认定更快。

## 假设与失效边界

数值解的误差受步长和学习场的光滑性影响，极少步求解不保证分布精确。条件信息不足时目标仍可能多峰，MSE 型样本监督不自动证明多样性或校准；GLIDE 也没有用同预算非 flow 预测器证明该模型家族不可替代。

## 相关概念
- [[Action Chunking]]
