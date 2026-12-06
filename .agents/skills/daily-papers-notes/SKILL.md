---
name: daily-papers-notes
description: |
  Generate close-reading notes for must-read recommendations and backfill links. English triggers: "generate paper notes", "batch paper notes". This is pipeline stage 3.

  论文笔记生成（3 步流水线的第 3 步）。为推荐论文生成精读笔记，
  链接回填到推荐文件；目录页默认自动刷新，git 自动化默认关闭。

  触发词："批量笔记"、"跑一下论文笔记"
---

## Language / 语言

英文请求执行 [English workflow](SKILL.en.md)；中文继续下文。先读取 [运行约定](../_shared/agent-runtime.md)，确定有效配置与 TEMP_DIR。


重要编码约束：读取和写入所有文档时，必须使用 UTF-8 格式。

> **开始前**: 先说一声 "开始整理笔记 📝" 并告知今天日期。

# 论文笔记批量编排

本 skill 只负责编排，不定义第二套论文笔记模板。论文正文和阅读质量统一由
`paper-reader` 负责。

## Step 0: 读取共享配置

运行 `python ../_shared/user_config.py` 读取有效配置。本项目偏好统一维护在 `_shared/user-config.json`；检查外部覆盖来源。

统一使用：

- `VAULT_PATH`
- `NOTES_PATH = {VAULT_PATH}/{paper_notes_folder}`
- `CONCEPTS_PATH = {NOTES_PATH}/{concepts_folder}`
- `DAILY_PAPERS_PATH = {VAULT_PATH}/{daily_papers_folder}`
- `AUTO_REFRESH_INDEXES`
- `GIT_COMMIT_ENABLED`
- `GIT_PUSH_ENABLED`
- `ENRICHED_INPUT = {TEMP_DIR}/daily_papers_enriched.json`

`GIT_PUSH_ENABLED` 只有在 `GIT_COMMIT_ENABLED=true` 时才可能为真。

`RECOMMENDATION_PATH` 使用上阶段实际传入的推荐文件；独立调用时按日期与请求语言定位，不猜测多份文件中的目标。

## 前置检查

1. 检查 `{TEMP_DIR}/daily_papers_enriched.json`。
2. 检查 `{RECOMMENDATION_PATH}`。
3. 任一不存在时，告知用户先运行前置流水线，然后停止。

## Step 1: 选择和匹配论文

1. 读取推荐文件的分流表，只选择“必读”论文；“值得看”和“可跳过”不自动生成。
2. 从标题和富化数据的 `method_names` 提取方法名。
3. 扫描 `{NOTES_PATH}`，按方法名和 arXiv ID 匹配已有笔记，跳过 `{CONCEPTS_PATH}`。
4. 不以“文件存在”作为完成依据，核对身份、阅读范围和实际解释深度。

## Step 2: 生成或修复笔记

对每篇必读论文依次处理：

1. 已有笔记先核对来源、阅读范围和精读深度；按 paper-reader 的建议人工检查准确性与叙事连贯性。可选运行基础文件检查器，但通过不代表精读完成。
2. 需要修复时把实际缺项传给 paper-reader，保留有效内容和用户批注；材料不可得时明确报告。
3. 新笔记使用实际 arXiv 链接或 PDF，显式要求精读；模板仅作参考，按论文特点自主组织问题、思想、方法与证据，避免逐项填表。
4. 每篇写后核对来源、关键公式/数字、阅读深度与解释衔接，读回确认保存。暂缓单篇 MOC/Git，由外层统一处理。

> **铁律**：所有“必读”论文都要处理。上下文不足时保存已完成结果，明确报告剩余数量，
> 不得默默跳过，也不得自行写简化版笔记绕过 `paper-reader`。

## Step 3: 笔记链接回填

### 3a. 建立笔记索引

扫描 `{NOTES_PATH}` 的所有论文笔记，跳过 `{CONCEPTS_PATH}`，建立：

```text
{文件名（不含 .md） -> 相对路径、arXiv ID}
```

### 3b. 匹配推荐条目

对推荐文件中每个 `### N.` 论文段落：

1. 从标题提取方法名或模型名。
2. 与笔记文件名进行不区分大小写匹配。
3. 使用 arXiv ID 和富化数据 `method_names` 复核，避免同名误匹配。

### 3c. 插入链接

可使用上游 `python backfill_links.py --recommendation "{RECOMMENDATION_PATH}" --notes-dir "{NOTES_PATH}"`，先确认论文身份；检查未匹配项及分流表链接。中文与英文标签均保留原语言。

在 `- **来源**:` 后插入：

```markdown
- 📒 **笔记**: [[笔记名]]
```

已有 `📒 **已有笔记**` 或 `📒 **笔记**` 时不重复添加。

## Step 4: 批量收尾

### MOC

只有在 `AUTO_REFRESH_INDEXES=true` 时，在所有论文处理完成后各运行一次：

```bash
python ../_shared/generate_concept_mocs.py
python ../_shared/generate_paper_mocs.py
```

### Git

Git 遵循有效配置与已有授权。用 `git -C "{VAULT_PATH}" rev-parse --show-toplevel` 核实仓库；只暂存本次笔记、必要附件、概念和索引，检查差异后提交，不使用 `git add -A` 混入 Vault 其他内容。push 另需启用/授权与远端可用。分别报告保存、MOC、commit、push 结果。

## 输出

完成后报告：

- 必读论文总数、成功数和剩余数。
- 新生成、修复、复用的笔记数量。
- 创建或补全的概念数量。
- 回填的笔记链接数量。
- MOC、Git 是否执行。

## 约束

- 默认复用已有概念，不预先批量创建概念；用户要求维护时再单独处理。
- 不复制 `paper-reader` 的模板、章节名、行数阈值或图表规范。
- 不用行数或固定结构作为质量代理；人工核对事实、解释深度与叙事，文件检查器仅作辅助。
- 不在批量过程中逐篇刷新 MOC 或逐篇提交 Git。
