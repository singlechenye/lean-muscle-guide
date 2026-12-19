<!--
本地项目元数据（用注释包裹，避免 GitHub 页面显示 YAML）
---
name: lean-muscle-guide
status: active
created: 2026-12-19
last_active: 2026-12-19
stack: [markdown, agent-skills, python-stdlib]
data_root: none
---
-->

# Lean Muscle Guide · 薄肌训练指导

[English overview](README.en.md) · [证据库](references/evidence.md) · [贡献指南](CONTRIBUTING.md) · [更新日志](CHANGELOG.md)

> 面向时间、预算和决策力都有限的上班族的循证「薄肌」Agent Skill：在健康约束下，把抗阻训练、蛋白质与整体营养、心肺适能、睡眠和久坐管理做成一份能长期坚持的低成本方案。

**重要声明：本项目仅提供一般健康教育与计划辅助信息，不是医疗器械、诊断工具或个体化医疗建议，也不能替代医生、注册营养师或康复/运动专业人士。** 如有基础疾病、正在用药、处于孕期/哺乳期、有进食障碍史，或运动时出现胸痛、眩晕、晕厥，以及月经紊乱、持续疲劳等警戒信号，请先咨询合格专业人员；急症请立即联系当地急救服务。AI 输出可能出错，使用前请核对证据库与原始文献。

## 这个项目是什么

「薄肌」是审美目标，不是医学指标。这个 Skill 把体型目标放在健康约束之下，帮助 Agent：

- 用最少的时间、预算和决策成本安排抗阻训练、蛋白质与整体饮食；
- 同时考虑心肺适能、睡眠、久坐、营养充足性和心理健康；
- 识别低能量可用性（REDs）等风险信号，并在需要时停止减脂、建议就医；
- 把长期健康寿命作为时间视角，而不是新增一套焦虑指标或消费项目。

它不会自动运行，也不会替用户做医疗决定。把仓库目录交给支持 [Agent Skills](https://agentskills.io/specification) 约定的客户端，由 Agent 在相关任务中加载 `SKILL.md`。

## 里面有什么

| 文件 | 解决的问题 |
|---|---|
| [`SKILL.md`](SKILL.md) | 入口：目标、五条铁律、三阶段流程、单次方案工作流、默认处方与禁止项 |
| [`references/evidence.md`](references/evidence.md) | 63 条编号证据（`E01`–`E63`），含结论、等级、适用边界与已知证据空缺 |
| [`references/training.md`](references/training.md) | 训练剂量、T0–T2 模板、动作库、渐进超负荷与停滞调整 |
| [`references/nutrition.md`](references/nutrition.md) | 蛋白与热量目标、外卖/食堂/便利店决策、补剂和营养充足性 |
| [`references/office-worker.md`](references/office-worker.md) | 上班族约束分层、作息嵌入、加班/出差/应酬 SOP 与 4 周复盘 |
| [`references/tracking.md`](references/tracking.md) | 用户档案、反馈、提醒任务、摄入与训练记录、拍照估算 SOP |
| [`references/health.md`](references/health.md) | 健康约束层、心肺适能、久坐、睡眠、心理与 REDs 红线 |
| [`references/longevity.md`](references/longevity.md) | 健康寿命时间轴、能测与不能测、补剂/药物与生物年龄检测的边界 |

全部指令与参考资料约 10 万字符，按需加载 7 个参考文件，避免一次把所有内容塞进上下文。仓库不需要安装依赖；可选的校验脚本只使用 Python 标准库。

## 快速开始

```bash
git clone https://github.com/singlechenye/lean-muscle-guide.git
```

仓库根目录就是技能目录。将整个仓库目录提供给支持 Agent Skills 的客户端，或按客户端的技能文档注册它；请保持 `SKILL.md` 与 `references/` 的相对位置不变。

不同客户端的技能目录和安装方式不同，请以你正在使用的客户端的当前文档为准。例如，采用个人技能目录的客户端通常会把技能放在 `~/.claude/skills/lean-muscle-guide/` 这样的独立目录中；**不要把本仓库直接解压覆盖进已有技能目录**。本仓库不内置任何密钥、账号或遥测。

使用时可这样提问：

- 「我是每天久坐的上班族，每周只能练两次、预算有限，想练薄肌。先帮我采集信息，再给初稿。」
- 「我常点外卖，怎么判断蛋白质和微量营养素够不够？哪些补剂值得买？」
- 「我 45 岁，想开始力量训练，但不想追生物年龄。给我一个能坚持十年的计划。」
- 「我最近很累、睡不好、训练也没进步，帮我看看是不是该停止减脂并就医。」

## 兼容性与宿主依赖

- **核心建议与参考文件**：任何能够读取本地 Markdown 文件的 Agent Skills 客户端都可以使用；知识主体是中文。
- **作者原始宿主能力**：`SKILL.md` 的 `allowed-tools` 保留了原稿的宿主工具名（如 `automation_create`、`WebSearch`、`WebFetch`），档案路径也使用了 `/workspace` 约定。这些名称与路径**不是通用标准**，公开版本未针对每个宿主逐一改写。请按你的客户端映射到等价工具，或由用户手动执行提醒与记录。
- **没有捆绑的服务**：本仓库没有 MCP 服务、提醒后端、在线文档服务或图像识别模型。若宿主不具备对应能力，不要假装已经创建了任务、文件或分析。
- **健康安全与同意**：无论使用哪个宿主，都应遵守 `SKILL.md` 中的安全筛查、证据标注和「建档、定时任务、长期文档逐项征得同意」要求。

## 隐私与安全设计

- 档案与饮食/训练记录可能包含敏感健康信息；只应保存在用户控制的位置，不应提交到公开 Issue、PR、日志或仓库。
- 不替用户默认开启长期记忆、定时提醒或记录文档；这些操作需要逐项明确同意，用户可查看、修改或删除。
- 拍照营养估算必须标注为 D 级工程估算和误差范围，不能当作精确摄入量或用来开热量处方。
- 不判读化验单、不诊断疾病、不给药物剂量，不推荐以抗衰老为目的的药物或补剂堆叠。
- 贡献时请只用合成示例，不要提交任何真实用户档案、照片、体检结果或账号信息。

## 证据与校验

证据库区分 A/B/C/D 等级并记录适用边界、利益冲突和证据空缺。`SKILL.md` 的规则要求量化或因果性建议标注 `[E##]`，且编号必须能在 [`references/evidence.md`](references/evidence.md) 找到。

运行校验脚本会检查：

- 技能名称、描述长度、frontmatter 与必需文件；
- 所有 `[E##]` 引用是否存在于证据库，是否有未被引用的编号；
- 正文里的 `references/*.md` 路径是否存在。

运行本地校验：

```bash
python scripts/validate.py
```

**这些检查只验证仓库结构和引用一致性，不等于对每条医学结论做了独立同行评审或临床验证。** 修改证据、数字或适用边界时，请阅读 [`CONTRIBUTING.md`](CONTRIBUTING.md) 并按其中要求提供可核验来源。

## 仓库结构

```text
lean-muscle-guide/
├─ SKILL.md                  # Agent Skill 入口（根目录）
├─ references/               # 按需加载的 7 个知识文件
├─ scripts/validate.py       # 无第三方依赖的结构/引用校验
├─ README.md                 # 中文主页
├─ README.en.md              # English overview
├─ CONTRIBUTING.md
├─ CHANGELOG.md
├─ LICENSE                   # MIT
└─ .gitignore / .gitattributes
```

## 参与贡献

欢迎提交问题、证据勘误、表达改进和对不同宿主的适配建议。请不要在 Issue 中粘贴自己的病历、照片、体检报告或其他人的健康数据。具体流程和证据要求见 [`CONTRIBUTING.md`](CONTRIBUTING.md)。

## 许可证

代码、指令与文档采用 [MIT License](LICENSE)。引用文献的版权归原作者/出版方所有；本仓库只提供书目信息与原创摘要，不转载受版权保护的全文。

## English overview

**Lean Muscle Guide** is a Chinese-language, evidence-cited Agent Skill for busy office workers who want a leaner, stronger physique without sacrificing health. It combines minimal-dose resistance training, practical nutrition, sleep, cardiorespiratory fitness and long-term healthspan guidance. It includes 63 numbered evidence entries, risk guardrails, and a consent-based three-stage workflow. See [`README.en.md`](README.en.md) for a concise English overview. Nothing here is medical advice.
