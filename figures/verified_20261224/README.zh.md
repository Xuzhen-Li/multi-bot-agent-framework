# multi-bot-agent-framework：零基础图解指南

[English](README.md)

本文件夹中的所有图都是**教学示意图**，由 [`scripts/`](scripts/) 里的 Python 脚本绘制。图中展示的是仓库文档描述的分工结构，**不含实测数据**。

## 1. 这个仓库是什么？

这个仓库收集了把工作分配给多个 AI 智能体和模型的规则、文档和一个小脚本：谁来规划、谁来写、谁来审，以及什么时候把一个子任务交给 Gemini 或 DeepSeek 等其他模型。

它最初是一个技能文件 [`SKILL.md`](../../SKILL.md)，用来写一段可以直接粘贴给 Primary 的提示词。其他文档补充了公开资料中的实践经验（[`docs/PRACTICE.md`](../../docs/PRACTICE.md)）、角色表（[`docs/ROLES.md`](../../docs/ROLES.md)）、审查循环（[`docs/REVIEW_LOOP.md`](../../docs/REVIEW_LOOP.md)）和调用外部模型的做法（[`docs/OUTSOURCING.md`](../../docs/OUTSOURCING.md)）。

下文会用到的术语：

- **Primary**：对外的总入口。它与主人沟通、写任务说明、做选择、汇总结果、合并。
- **主人**（owner）：用户，负责定目标和做需要主人决定的事。
- **任务说明**（brief）：交给执行者的书面任务描述。
- **角色 bot**（role bot）：来自小型共享池的 bot，一次任务只担任一个角色。
- **冻结快照**（frozen snapshot）：完成的草稿存进新文件夹并附校验值，审查期间不能再改。

## 2. 谁负责什么？

![角色总览](fig01_roles_overview.png)

**图 1.** 主人与 Primary 沟通。Primary 使用三类帮手：每个项目一个项目负责人（“Unassigned”）、共享的角色 bot 池（执行、审查、润色、只看不动手的规划者），以及可选的外部模型，通过 [`scripts/ask_model.py`](../../scripts/ask_model.py) 调用。

| 角色 | 做什么 | 不做什么 |
| --- | --- | --- |
| Primary | 与主人沟通、写任务说明、做选择、合并 | 自己写长篇内容 |
| 项目负责人 | 保管一个项目的状态和历史 | 同时接第二个项目 |
| 执行者 | 在沙箱里完成工作，冻结每个快照 | 审查自己的快照 |
| 审查者 | 读冻结快照，写审查意见，给出 PASS 或 FAIL | 修改文件 |
| 润色者 | 改写已完成的文字，使其更易读 | 改动事实、数字、命令 |
| 只看不动手的规划者 | 给出方案、比较或视觉检查 | 登录、修改、开 PR |

## 3. 角色只在一次任务内有效

![角色生命周期](fig02_role_assignment_lifecycle.png)

**图 2.** 角色是写在任务说明里的一次分工，不是 bot 名字里的永久头衔。角色 bot 被借出、拿到一个身份、完成这项任务，然后释放。之后别的项目可以给它另一个身份。如果某个位置正忙，任务说明里要写明，Primary 选择等待或换一个空闲位置，而不是新建 bot。

## 4. 审查循环

![审查循环](fig03_review_loop.png)

**图 3.** 写作者冻结草稿。审查者阅读冻结的文件夹，只写审查意见。意见分**阻塞**（合并前必须修改）和**非阻塞**两类。每份报告以 PASS 或 FAIL 结尾；FAIL 表示至少有一条阻塞意见。主智能体逐条决定如何处理，把修改交回原写作者，下一版放进新文件夹。循环一直持续到所有审查者都给出 PASS。同一条意见第三次出现时，停止并询问主人。所有审查者 PASS 之后才润色，润色后再做一次差异比对。

## 5. 把一个子任务交给另一个模型

![外部模型](fig04_outside_models_and_ask_model.png)

**图 4.** 四种做法：强模型规划、便宜模型执行；跨模型家族审查；长上下文阅读；只做润色。脚本 [`scripts/ask_model.py`](../../scripts/ask_model.py) 把一个提示词文件发给兼容 OpenAI 格式的接口，并保存回答。如果回答文件或 `.meta.json` 已存在，它会拒绝覆盖；它在 `.meta.json` 中记录 sha256 和 token 用量；模型没有返回回答文字时，以代码 3 退出。`--dry-run` 只打印请求，不联网。需要主人决定的事、删除、发布和安全拒绝不交给其他模型。

## 6. 一个完整示例

![示例流程](fig05_example_end_to_end.png)

**图 5.** 示例来自 [`examples/gemini-deepseek-review.md`](../../examples/gemini-deepseek-review.md)：DeepSeek 规划，执行 bot 写作，Gemini 和一个领域审查 bot 审查，润色 bot 只改文字，最后开 PR。预定结果是一个只新增 `docs/METHODS.md` 的 PR。

## 7. 复现这些图

```bash
cd figures/verified_20261224
python3 scripts/generate_figures.py            # 需要 Python 3 和 Pillow；字体用 Noto Sans CJK 和 DejaVu Sans Mono
```

脚本把 5 张 PNG 写入 `figures/verified_20261224/`，不会覆盖已有文件。如果文件已存在，可以把另一个输出文件夹作为第一个参数传入。许可和 SHA-256 校验值见 [`FIGURE_ATTRIBUTION_20261224.md`](../../FIGURE_ATTRIBUTION_20261224.md)。
