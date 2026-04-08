# Harness Build Skill

Harness Build Skill 是一个面向 monorepo 的、由项目画像驱动的 Harness 搭建项目。

它要解决的问题很直接：

1. 先填写一份项目画像文档
2. 再让一个可复用 skill 读取这份文档
3. 根据真实项目事实，生成一套清晰的 Harness 结构

这样就能把“通用 Harness 结构”和“项目专属规则”分开。

## V2 做了什么

这个分支在早期 bootstrap 工作的基础上，加了一层更抽象的能力：

- `harness-from-profile/`：新的可复用 skill
- `docs/generated/harness-profile-template.md`：先填写的项目画像模板
- `docs/design-docs/`：为什么这样抽象的设计说明
- `docs/exec-plans/`：这个仓库自己的 active/completed 执行记录
- 仓库级文档：让这个项目自己也用同样的 Harness 结构

## 核心结构

```text
通用 Harness
  <- 文件结构
  <- 文档职责
  <- plan 系统
  <- archive 规则

项目画像
  <- 项目目标
  <- repo 地图
  <- workflow
  <- routing 规则
  <- 质量优先级

skill
  <- 读取画像
  <- 搭建 Harness
  <- 填充稳定文档
  <- 缺信息时留下 TODO
```

## 快速开始

### 1. 先填写画像

从 `docs/generated/harness-profile-template.md` 开始，生成目标仓库自己的 `HARNESS_PROFILE.md`。

### 2. 再使用 skill

把 `harness-from-profile/` 放到你的 Pi skills 目录，然后在目标仓库调用它。

```text
Use $harness-from-profile to bootstrap this monorepo from HARNESS_PROFILE.md.
```

### 3. 或者直接跑脚本

```bash
python3 harness-from-profile/scripts/bootstrap_harness_scaffold.py \
  --template monorepo \
  --target /path/to/target-repo \
  --project-name my-project
```

脚本负责生成稳定骨架，skill 负责把真实画像翻译成具体 repo 文档。

## 历史材料

这个仓库已经有一套早期成果：

- `harness-bootstrap/`
- `agent-harness-minimal/`
- `Harness engineering_ leveraging Codex in an agent-first world _ OpenAI.pdf`

V2 不删除这些历史，而是在它们旁边增加一层“由画像驱动”的抽象能力。
