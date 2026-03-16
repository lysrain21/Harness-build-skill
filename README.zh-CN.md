# Harness Bootstrap

Harness Bootstrap 是一个面向 agent-first 工作方式的最佳实践型 Harness 脚手架。它把 OpenAI 在 2026 年 2 月 11 日发布的《Harness engineering》文章中的核心方法，整理成一个可复用 skill，加上三套可直接复制的仓库模板。

这个仓库面向希望让 agent 依赖“仓库内事实”而不是“聊天上下文记忆”的团队。它可以作为软件工程、科研流程、以及一般运营/知识工作系统的高质量起点。

## 为什么要做这个

大多数团队不需要一份超长的 agent 操作手册，而是需要一个小而清晰的操作系统：

- 用 `AGENTS.md` 做目录，而不是百科全书
- 用版本化文档做系统事实来源
- 明确 invariants、边界和验证方式
- 把 active plans 和 debt tracking 放进仓库
- 用持续 cleanup 防止 agent 输出逐渐漂移

这正是这个脚手架提供的能力。

## 你会得到什么

- `harness-bootstrap/`：可复用的 skill 包
- `harness-bootstrap/scripts/bootstrap_harness.py`：确定性的 scaffold 复制脚本
- `harness-bootstrap/assets/templates/software`：面向代码仓库的 Harness 模板
- `harness-bootstrap/assets/templates/research`：面向科研与 eval 的 Harness 模板
- `harness-bootstrap/assets/templates/general`：面向通用工作流的 Harness 模板
- `agent-harness-minimal/`：保留下来的原始最小样板，作为参考来源

## 快速开始

把 `harness-bootstrap/` 放到你的 Codex skills 目录中，然后直接调用：

```text
Use $harness-bootstrap to scaffold an agent-first Harness for this repository.
```

如果你不走 skill 运行时，也可以直接用脚本生成：

```bash
python3 harness-bootstrap/scripts/bootstrap_harness.py \
  --template software \
  --target /path/to/your-repo \
  --project-name my-product
```

生成之后，先做这四件事：

1. 重写 `AGENTS.md`，让它只指向真实存在的 repo 文档。
2. 把真实的 ownership 和 boundary 写进 `docs/architecture/monorepo-map.md`。
3. 把 `docs/validation/checks.md` 里的占位内容换成真实命令。
4. 对非 trivial 任务，在 `plans/active/` 下写第一份计划。

## 模板选择

### `software`

适合以产品代码、服务、共享包、基础设施为主的仓库。

### `research`

适合以数据集、实验、分析、benchmark、eval 输出为主的仓库。

### `general`

适合以工作流、参考资料、交付物、自动化为主，不是传统代码仓库核心形态的系统。

## 设计原则

这个脚手架坚持几条强原则：

- 让仓库内知识成为唯一可发现、可版本化的事实来源
- 用 progressive disclosure 替代一个超大的说明文件
- 一旦规则重复出现，就尽量机械化落地
- 把验证和 cleanup 当成系统本身的一部分
- 优先优化 agent 的可读性，而不是只优化人类的直觉

## 仓库结构

```text
.
├── harness-bootstrap/
│   ├── SKILL.md
│   ├── agents/openai.yaml
│   ├── scripts/bootstrap_harness.py
│   ├── references/
│   └── assets/templates/
├── agent-harness-minimal/
└── task.md
```

## 项目定位

这个项目的目标，是成为当前基于 Codex 风格 agent 搭建 Harness 系统时，最好用、最容易落地的实践型脚手架：足够小，可以快速采用；足够有原则，能让 agent 稳定工作；也足够灵活，可以适配软件、科研和通用工作流。
