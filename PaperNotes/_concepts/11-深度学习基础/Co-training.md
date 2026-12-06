---
type: concept
aliases: [共训, 联合训练]
---

# Co-training

## 定义
把多种任务或多种来源的数据放在同一个训练过程中，让模型共享表示。

## 数学形式
$$
\mathcal{L}=\sum_i \lambda_i \mathcal{L}_i
$$

## 核心要点
1. 适合把外部知识迁移到目标任务。
2. 数据源之间可能互补，也可能负迁移。
3. 关键是统一输入输出接口。

## 代表工作
- [[PaperNotes/Embodied_AI/Pi05|Pi05]]: 把机器人、网页、高层语义和语言指令一起共训。

## 相关概念
- [[Vision-Language-Action Model]]