---
type: concept
aliases: [渐进接收, Progressive Message Reception]
---

# Progressive Reception

## 定义

渐进接收是一种异步消息决策机制：接收者每获得一条新消息就更新决策置信度，信息足够时立即停止等待。

## 数学形式

$$
H\left(P(a\mid\bar m_i,m_i)\right)\le I.
$$

## 核心要点

1. 在通信信息收益与动作等待成本之间动态折中。
2. 需要最大等待时间防止不确定性始终过高造成无限等待。
3. 停止后可通过 ACK 释放其他发送链路的通信资源。

## 代表工作

- [[PaperNotes/Multi_Agent_RL/VIL2C|VIL2C]]：把熵停止条件与高 VoI 消息优先到达相结合。

## 相关概念

- [[Entropy]]
- [[Asynchronous Communication]]
- [[Communication Delay]]
