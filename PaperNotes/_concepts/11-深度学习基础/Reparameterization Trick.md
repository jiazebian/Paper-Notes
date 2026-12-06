---
type: concept
aliases: [重参数化技巧, Reparameterization Trick]
---

# Reparameterization Trick

## 定义
将随机采样写成可微参数变换加独立噪声，使随机隐变量模型可以通过反向传播训练。

## 数学形式
$$z=\mu+\sigma\odot\epsilon,\quad \epsilon\sim\mathcal{N}(0,I)$$

## 核心要点
1. 常用于 VAE 和随机 latent 表示学习。
2. 允许梯度流过分布参数 $\mu,\sigma$。

## 代表工作
- [[PaperNotes/Multi_Agent_RL/CoDe|CoDe]]: 从意图分布 $\mathcal{N}(\mu_i^t,\delta_i^t)$ 采样可训练意图向量。

## 相关概念
- [[Variational Autoencoder]]
- [[KL Divergence]]
