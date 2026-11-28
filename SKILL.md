---
name: legal-redactor
description: "在本地为中文法律文书脱敏、去标识或匿名化。适用于向在线 AI、法院或对方当事人提供材料，以及公开改写或裁判文书上网前的脱敏。"
---

# 中文法律文书脱敏

这是仓库入口。开始处理前先阅读[法律文书脱敏 Skill 全文](skills/legal-document-redactor/SKILL.md)；安装、命令和交付规则均以该文件为准。安装到 Agent 时使用整个 `skills/legal-document-redactor/` 目录，不要只复制此入口。

- [安装与检查](skills/legal-document-redactor/SKILL.md#安装与检查)：在本机准备 CLI 和检查可选组件。
- [选择模式](skills/legal-document-redactor/SKILL.md#先选模式)：先确认文书去向，再区分 `ai`、`production`、`publish` 与 `judgment-online`。
- [校验与交付](skills/legal-document-redactor/SKILL.md#校验与交付)：检查残留与审计结果，并用本地 ledger 还原在线 AI 回复中的替身。
- [不可妥协](skills/legal-document-redactor/SKILL.md#不可妥协)：只处理本地副本，扫描件人工复核；原件、账本和审计文件不外传。
