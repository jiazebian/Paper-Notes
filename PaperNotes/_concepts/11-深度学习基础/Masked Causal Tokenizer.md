---
type: concept
aliases: [掩码因果编码器, 掩码因果历史编码器]
---

# Masked Causal Tokenizer

## 定义

把已收到观测与缺失占位符按因果顺序编码为历史潜块的模型，使后续预测和决策不必先显式生成所有旧缺失位置。

## 输入与输出

输入为每个 agent 自己的观测 embedding 序列：已暴露位置读真实投影，未收到位置读 learned mask。输出为每个观测时间位置的潜块；GLIDE 默认每块两个宽 32 的 token，完整历史和 masked 历史共享参数但输出可不同。

## 工作机制

先将原始观测线性映射到宽 64，在投影之后执行 mask 替换。加入 learned latent tokens，用 within-step attention 聚合本步内容，再由 temporal causal attention 聚合之前对应 token 的表示。latent 输出经投影和 tanh 形成潜块。新包迟到时回填其生成位置，刷新受影响的后续因果编码，而非把该包当当前观测。

## 数学形式与训练信号

$$
\bar z_{i,u}=E_\phi(\bar o_{i,0:u}),\qquad
\mathcal L_{\rm mask}=\mathbb E\|D_\omega(\bar z_{i,u})-o_{i,u}\|_2^2.
$$

bar o 是 embedding 替换的简记。GLIDE 实现同时重建完整与 masked 两支；完整编码的 stop-gradient 副本给生成器作标签。推理保留 encoder 与历史缓存，不需要 decoder 或训练标签。

## 变体与区别

W_enc=1 去掉 tokenizer 的时间聚合，但不等于去掉 generator 自己的历史 attention。mask token 是输入占位符，不是生成潜块；已收到位置的 causal encoding 也可能因更早 mask 而偏离 complete-history encoding。

## 假设与失效边界

历史需含有预测或决策信息；固定长度编码不是无损信息保证。依赖正确时间戳、缓存刷新和直接注意窗定义，无法凭 mask 恢复不可观测随机事件。对突发、持续缺失的泛化还受合成 mask 分布影响。

## 代表工作

- [[PaperNotes/Multi_Agent_RL/GLIDE|GLIDE]]：Sec. 4.2、Eq. 19–21、Appendix B.2/C.1、Fig. 10(a)。默认 W_enc=16，2 层步内加 1 层时序 attention；tokenizer history 变体平均胜率 25.6%，per-step 19.5%，四种子变异较大，不能只凭均值宣称显著优势。
