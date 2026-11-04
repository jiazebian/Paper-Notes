# 论文工作流更新：总计划与会话交接

本文是 Obsidian Vault 项目内论文工作流的总计划，不代表另建了名为 dailypaper-skills 的项目。
项目根目录：`D:/Users/Jacob/Documents/Obsidian Vault`。

## 总目标

把本地找论文、精读与笔记工作流迁入项目，吸收上游改进，保留用户的精读偏好，更新研究方向，最后建立 Git 管理并上传到用户自己的仓库。

## 六个阶段与当前进度

| 阶段 | 内容 | 完成标准 | 状态 |
| --- | --- | --- | --- |
| 1 | 核对规则、Git、本地定制，备份技能和配置，记录上游版本 | 可追溯、可恢复，有逐文件差异和内容基线 | 已完成 |
| 2 | 项目级技能迁移、升级、合并本地精读偏好 | 完整七个技能与共享依赖落地，配置迁移，离线检查通过 | 已完成；2026-11-04 新会话宿主清单已确认发现全部七个项目级技能，真实运行验证留在阶段 4 |
| 3 | 更新具体研究方向和筛选偏好 | 按用户提供的新方向统一研究兴趣、关键词、排除项、分类、数量和相关项目检索词 | 已于 2026-11-04 完成；六个核心方向已配置，关键词用英文、说明以中文为主，top_n=15，保留排除项，离线检查通过 |
| 4 | 真实流程验证 | 跑一次论文推荐、一次指定论文精读，检查笔记深度、图表、概念、链接、索引及批注保护 | 进行中；指定本地 PDF 的单篇精读已完成，完整推荐流水线尚未运行 |
| 5 | 项目 Git 管理 | 核实已有 Git 元数据，确定追踪范围和忽略规则，形成可审查本地提交 | 已完成；已形成 Vault 导入提交，明确追踪范围与忽略规则，连接 origin/main |
| 6 | 上传用户自己的仓库 | 确定仓库地址、公开性及上传内容，配置远端并推送，核对结果 | 已完成；原 main 保存在 Quadrupedal_control，Vault 已发布到 main，并核对远端分支 |

## 已完成的实现与约定

- 技能根目录：`.agents/skills/`。七个技能为 daily-papers、daily-papers-fetch、daily-papers-review、daily-papers-notes、paper-reader、generate-mocs、github-trending；_shared 不算技能。
- 日常推荐：daily-papers → fetch → review → notes → 逐篇 paper-reader，最后统一刷新目录。单篇直接用 paper-reader，开源项目趋势按需用 github-trending。
- 只维护一个配置文件：`.agents/skills/_shared/user-config.json`。不新增 local 或全局个人配置。
- 阶段 3 已更新研究方向：VLA、VLN、world models、diffusion models、flow matching、reinforcement learning；top_n=15、candidate_pool_size=30，保留 Agent 语义评分。
- 精读以核心创新为叙事单位：每点就地结合语言机制、公式与符号、图表和实验检验。保留证据盘点、总体信息流、模块六项解释、训练推理闭环、深度概念与自测；不再拆成独立机制/公式/图表三大章节。
- 图表只挑重点，就地解释核心机制、主要结果与关键消融；不生成覆盖清单，不逐图登记或解说，也不要求枚举全部公式。吸收上游简短前置研究判断、版本追踪、保存确认及已有笔记保护。
- 上游版本、来源和许可证见 UPSTREAM.md、LICENSE；本地合并说明见 LOCAL-CHANGES.md。
- 已有笔记、用户级旧技能与 Git 未修改。阶段 2 的 13 项离线检查通过，50 个新增文件已校验散列。2026-11-04 已确认宿主发现；真实论文工作流尚未验证。

## 2026-11-04 宿主发现核对与阶段 3 讨论

- 发现依据为本会话宿主注入的 Available skills 清单，而非仅检查文件存在。七项均列在技能根 r6（`D:/Users/Jacob/Documents/Obsidian Vault/.agents/skills`）下：daily-papers、daily-papers-fetch、daily-papers-review、daily-papers-notes、paper-reader、generate-mocs、github-trending。
- 同一清单也发现 r0（`C:/Users/Jacob/.codex/skills`）中的六个同名旧技能，缺少 github-trending；只读目录核对也确认这些旧副本仍存在。后续使用项目级路径，避免混用；本次未删除或修改用户级技能。宿主发现不代表已验证同名技能的自动选择行为。
- 已读取 ROADMAP.md、同目录 LOCAL-CHANGES.md 和唯一配置 `.agents/skills/_shared/user-config.json`；未重复迁移。
- 讨论前的历史配置覆盖人形控制、人类交互与动作、第一视角、VLA/VLN/世界模型、灵巧操作、重建和仿真，top_n=30；现已由下述阶段 3 配置替代。
- 用户确认关注 VLA/VLN、world models、diffusion models、flow matching、RL，并选择 top_n=15，聚焦核心方向。未提供相对排序，因此六个方向均列为核心，不额外划分次级方向。用户已澄清：英文仅用于研究方向关键词，对话及技能内容仍以中文为主。
- 已更新唯一配置 `.agents/skills/_shared/user-config.json`：六条 research_interests、匹配的召回关键词和领域加分词，arXiv 分类 cs.RO/cs.CV/cs.AI/cs.LG/stat.ML，top_n=15，以及九条项目检索式。旧的人形/灵巧操作/重建/仿真不再单独作为主线，但与新核心方向相关的应用仍可入选。
- Diffusion models、flow matching 和 RL 不限于机器人应用；保留已讨论的 negative_keywords，对排除主题的应用仍降低优先级。路径、评分后端/模型/阈值和自动化开关保持原值；candidate_pool_size=30，用于筛选最多 15 篇推荐。
- 语言偏好（已纠正此前误解）：研究方向名称、检索关键词及项目检索式用英文，research_interests 的解释以中文为主并保留英文术语。对话、技能说明、推荐和论文/概念笔记默认以中文为主，用户另行指定时再切换。此前“工作流输出默认英文”的记录无效。现有中文 SKILL.md 及中文运行约定继续适用，不需改写技能文件或移除英文支持，也不新增未受支持的语言配置字段。
- 离线检查：JSON 解析成功，配置加载器返回更新后的配置，内存评分请求包含六个方向及 requested_top_n=15。未执行论文抓取、真实评分、笔记生成或 MOC 刷新。语言澄清后再次核对英文关键词和中文说明，配置加载正常。
- 时间范围未改动：按每次请求指定，无指定时默认当天；用户未要求更改默认范围。
- 本次边界：不运行真实论文流水线或 MOC，不改已有论文笔记，不删除旧技能，不执行任何 Git 操作；不自动进入阶段 4、5、6。

## 新会话优先任务及停止点

1. 以此 Vault 为工作目录，读取本文及 LOCAL-CHANGES.md。
2. 项目级技能发现已于 2026-11-04 确认，无需重复迁移；后续按项目级路径使用。
3. 用户级六个同名旧技能及专用 _shared 已按用户要求移出发现目录；恢复副本在下述审计目录。当前会话注入清单可能仍含旧条目，新会话的发现结果尚待确认。
4. 阶段 3 已完成，读取上述已确认的方向和语言偏好（仅关键词英文，其余以中文为主）；不重复迁移，不回退到旧研究兴趣。
5. 阶段 4 的 GLIDE 单篇精读已完成；下一步仅在用户要求后运行一次完整推荐，核对 15 篇上限与新方向筛选。不自动进入阶段 5、6。

阶段 2、3 已完成，阶段 4 已完成单篇精读部分；完整推荐、旧技能移除及 Git 操作继续遵循用户后续明确指令。

## 2026-11-04 阶段 4：GLIDE 单篇精读验证

- 用户指定本地 `PaperNotes/assets/pdfs/AAMAS_2027_GLIDE__Learning_Delay_Compensation_for_Cooperative_Agents_from_Timely_Experience.pdf`，本次明确阅读请求授权单篇精读及配置启用的概念/索引收尾；此前不运行真实流程的限制不再用于阻止这次指定阅读，但不扩展为完整推荐或 Git 授权。
- 使用项目级 paper-reader 中文流程，完整读取 19 页（正文、参考文献、附录 A–E）；来源为匿名 Submission 642，未将 AAMAS 2027 页眉当成录用证明，记录 PDF 散列与实际版本。
- 新增 `PaperNotes/GLIDE.md` 与九张原 PDF 裁剪图；登记 17 幅 Figure、6 张 Table、65 个编号公式和两个 Algorithm。主笔记讲解五个模块、训练推理闭环、stop-gradient、h/K/W/W_enc、配对诊断与证据边界。
- 新增概念 Timely Training and Delayed Execution、Masked Causal Tokenizer、Generative Latent Delay Compensation；在保留原内容的前提下扩充 Flow Matching、QMIX、Delay Compensator 三页，补入 GLIDE 代表工作。
- 完整笔记深度校验及六个机制概念校验通过；本地图片大小/路径、主笔记链接和公式/图表登记完整性检查通过。图片脚本确认无外链，九张本地图另行验证，不把脚本报告的零外链误当作零插图。
- 按有效配置刷新中文概念索引和论文索引：概念索引更新三页、其余五页未改；论文索引新建一页、更新两页、其余十页未改。已用写入前散列核对已有论文笔记未被修改，既有 Markdown 无删除；本次既有文件变化仅三个相关概念及五个生成索引。
- 质量边界：结构校验不代表复现实验。MPE 场景占位、MPE1 回报符号、主表与部分附录图的统计口径、单 seed 多 checkpoint 误差条及缺少实际耗时测量均在笔记明确标注。未运行论文训练/评估代码、完整推荐或 Git，未删除用户级旧技能。
- 下一步：用户指定推荐时间范围后再验证一次完整推荐链路；已有笔记批注的合并保护还没有真实冲突样例，本次仅验证已有论文未被覆盖，不能报告所有保护分支都已实测。

## 2026-11-04 阶段 4 反馈修订：创新点内融合解释

- 用户明确不喜欢 GLIDE 的核心创新、公式、图表彼此分离。已按要求修改项目级 paper-reader 的双语入口、模板、质量规范及校验器，并同步 daily-papers-notes 批量调用提示，避免后续批量生成恢复旧结构。
- GLIDE 已按三个创新点重组：TTDE 问题设定、动作条件潜空间生成与合作决策、掩码历史编码与有限补全。每点按机制→就地数学→相关图表和验证→边界衔接；公式不再集中独立成章，保留全部来源信息、九张图及覆盖记录。基础 QMIX/decoder 在相关创新中作为支撑组件解释。
- 验证通过：两技能 quick_validate、GLIDE 深度校验、六关联概念校验、九张图片引用、17/6/65 覆盖记录和本地章节锚点。反例测试确认分离结构、移走局部公式/图表、遗漏模块深度和独立公式章会失败；英文路线保持一致，中文仍为主要语言。
- 修订前备份位于 `C:/Users/Jacob/tmp/glide-structure-20261104/`。本轮不新增概念、不重新抓取论文、不改研究配置或其他论文笔记，不修改用户级技能，不执行 Git。阶段 4 仍未完成：完整推荐链路及真实批注冲突保护分支待后续验证。
- 下一步：用户审阅 GLIDE 新结构；之后按用户指令决定是否运行完整推荐验证，不擅自进入 Git 阶段。

## 2026-11-04 阶段 4 反馈补充：精选图表

- 最新偏好：取消图表覆盖清单，不逐一解释每张图表，只选重点。这替代前面历史执行记录中的全部图表/公式登记和固定五项图解要求。
- 已同步修订 paper-reader、批量调用提示、双语模板与规范、校验器；不再要求每个创新点配图或每图固定字段。关键公式与机制解释保持深度，精选证据不回避反例。
- GLIDE 已删除覆盖清单及非重点逐图说明，插图由九张精简为 Fig. 3/4/8/10/11 五张，采用自然段解释；保留主表、关键数值、核心数学、统计边界及原附件。
- 新版笔记与技能检查通过；无覆盖表、无固定图解标签、某创新不配图的合法写法不再误报。后续仍待用户审阅及完整推荐链路验证；不执行 Git 或旧技能清理。

## 2026-11-04 用户级旧技能移除

- 用户明确跳过上一轮建议的文档整理与离线整体验收，只执行旧技能清理。本次未执行这两项，也未运行找论文工作流或 Git 操作。
- 已移出 `C:/Users/Jacob/.codex/skills/` 的旧目录：daily-papers、daily-papers-fetch、daily-papers-review、daily-papers-notes、paper-reader、generate-mocs，以及其专用依赖 _shared。
- 直接递归删除命令被执行策略拦截且未执行，未提供更详细拒绝原因；随后使用可恢复的归档移除方式，将旧安装移到 `C:/Users/Jacob/dailypaper-migration-audit/user-skill-removal-20261104-4416fd1a/`，不永久销毁副本。归档清单为 archive-manifest.json。
- 已核对原位置不再有上述目录，Vault 内七个项目级 SKILL.md 均仍存在；未修改项目技能、研究配置或笔记。用户级 .system、.agents、.git 保留原状。
- 文件系统中的重复安装已移除；本会话技能清单为启动时注入的快照，不能据此宣称宿主已即时刷新。下一次从 Vault 开启会话时可确认只发现项目版论文技能。

## 2026-11-04 分支迁移与 Vault 发布准备

- 用户指定仓库 `https://github.com/jiazebian/Paper-Notes`，明确要求原 main 保存为 Quadrupedal_control，当前 Vault 提交到 main；随后确认只上传论文、技能和文档，排除 Career、欢迎.md、.obsidian。
- 本机 Git 凭据可访问仓库。原 main 为 `d0e16d1cd6ef8e84caf622d5610f2b64ad1dd033`，未发现同名 Quadrupedal_control 分支；原分支完整历史保留，不混入新 Vault 内容。
- Vault 中 .git 是空目录、没有 HEAD；未清空任何有效历史。隔离 Git 准备目录为 `C:/Users/Jacob/dailypaper-migration-audit/publish-20261104-e096240e/repository/`，从远端取回原历史并准备独立的新 main。
- 提交范围：.agents 项目技能、PaperNotes（含论文 PDF/图像附件）、docs、DailyPapers（当前为空）以及根目录论文笔记 BCRBC算法.md；新增 .gitignore 排除用户指定私人/本机内容、凭据文件和运行缓存。初始范围约 42 MB，无单文件超过 50 MiB，选中文本未命中常见凭据模式。
- 发布使用原 main 精确提交的 force-with-lease，并以 atomic push 同时创建历史保存分支与更新 main；若远端 main 或目标分支变化则停止，不覆盖他人新提交。发布后核对远端并将有效 Git 元数据接入 Vault。
- 本次授权仅涉及上述仓库与范围，不包含真实找论文工作流、其他私有目录或其他仓库。

### 发布结果

- 原 main 的完整提交历史已保存在远端 `Quadrupedal_control`，分支尖端仍为 `d0e16d1cd6ef8e84caf622d5610f2b64ad1dd033`，未改写原历史。
- 新 main 从独立的 Vault 根提交 `302fcf1988bc2da822baaaf43eed6b8f533be27b` 开始，含 238 个文件。已用带精确 lease 的 atomic push 同时创建旧历史分支与切换 main，远端核对成功；仓库默认分支仍为 main。
- 后续仅提交本节发布记录，采用正常快进推送；将隔离目录中已验证的 Git 元数据复制到 Vault 原空 .git，使当前 Vault 直接跟踪 origin/main。原论文、技能和私人目录未被 checkout 或替换。
- 约定提交范围内的文件已核对，Career、欢迎.md、.obsidian 不在新 main 中，由 .gitignore 排除；原分支原有内容按用户要求完整保留。当前 DailyPapers 为空，Git 不追踪空目录。
- 远端为 `https://github.com/jiazebian/Paper-Notes.git`。迁移准备与审计目录为 `C:/Users/Jacob/dailypaper-migration-audit/publish-20261104-e096240e/`。阶段 4 的完整推荐验证仍未运行；没有因此自动启用技能的 git_commit/git_push 开关。

## 后续待用户确定的信息

- 研究方向和 top_n=15 已确认，相对优先级可按需细化；下一次真实运行的时间范围尚待指定（否则默认当天）。
- 单篇验证论文已确定并完成：GLIDE；完整推荐的时间范围及运行请求仍待用户指定。
- Git 上传范围：仅工作流、论文笔记，还是整个 Vault；不能将 Career 等其他内容默认上传。
- 仓库地址或创建要求，以及公开/私有选择。

## 审计与恢复资料

阶段 1、2 的独立审计目录：`C:/Users/Jacob/dailypaper-migration-audit/stage1-20261104/`。
重点文件：STAGE1-REPORT.md、STAGE2-COMPLETED.md、backup-manifest.json、backup/skills、stage2-install-manifest.json、stage2-local-changes.diff、stage2-validation.json。

已发现但未处理：原技能目录与 Vault 的 .git 目录在检查时无法被 Git 识别；不能假定原仓库历史、分支和远端有效，也不能直接清空后重新初始化。

后续会话完成工作后应更新本文，清楚区分已执行、已验证和待验证，不重复执行已完成迁移。本文记录计划和边界，不替代用户当次指令。
