---
type: concept
aliases: [生成式潜空间延迟补偿]
---

# Generative Latent Delay Compensation

## 定义

以可用历史和已执行动作预测尚未到达观测的潜表示，再用该表示辅助当前决策的状态估计机制；输出是潜块，不必先重建完整观测。

## 输入与输出

输入包括每 agent 的已收到观测编码、mask-history 编码、过去自身动作和生成噪声；目标位置 u 只能读到 a(u−1)。输出为缺失位置的生成潜块，接到决策特征网络和动作头，训练时也可以经 decoder 重建观测。

## 工作机制

先确定最近 h 个候选位置，对窗内缺失块按时间从旧到新完成；窗外缺失保留 masked-history 编码。每块从高斯噪声出发，在固定历史条件下做 K 次 endpoint refinement；再在 signal=1 前向读取特征。早期完成块成为后期条件，但不必跨全部旧历史递推。

## 数学形式与训练信号

$$
z^{(j+1)}=z^{(j)}+
\frac{F(z^{(j)},j/K,c)-z^{(j)}}{K-j},\qquad
\hat z=z^{(K)}.
$$

GLIDE 以 detached 完整潜块为 endpoint/sample MSE 标签，另用 generated-reconstruction 与 TD 训练当前生成结果。历史条件与前级完成块停止梯度，避免长递推反传。推理保留网络，按位置复用采样噪声，参数固定。

## 变体与区别

区别于直接回归原始观测的确定补偿器，也区别于为策略搜索未来候选动作的 world-model planning。h 是跨时间补全长度，K 是单块内部求解次数；h=0 绕过采样，但可保留相同特征网络用于公平对照。

## 假设与失效边界

依赖局部历史可预测性与训练/部署动力学关系；更长窗口增加计算和误差递推。小 latent MSE 不保证 greedy action 不变，还取决于 Q margin。有限 K 生成不是精确连续流，也没有自动的多峰校准或任意延迟泛化保证。

## 代表工作

- [[PaperNotes/Multi_Agent_RL/GLIDE|GLIDE]]：Eq. 7–16、20、37–41 与 Algorithm 1–2。默认 h=1、K=2，仅当前缺失块生成；Fig. 8–9 的同权重配对诊断表明动作一致率和潜误差改善，Fig. 10 表明 full completion 不一定优于有限 h。
