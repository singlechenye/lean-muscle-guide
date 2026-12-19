# Changelog

本项目的显著改动会记录在此。版本号遵循 [Semantic Versioning](https://semver.org/lang/zh-CN/) 的公开版本约定。

## [1.0.0] - 2026-12-19

### Added

- 首次公开发布 `lean-muscle-guide`：根目录 `SKILL.md` 与 7 个按需加载的参考文件。
- 63 条编号证据（`E01`–`E63`），包含结论、证据等级、适用边界、利益冲突和已知证据空缺。
- 中文 README、英文概述、MIT License、贡献指南和本更新日志。
- 无第三方依赖的 `scripts/validate.py` 校验脚本。

### Changed

- 仅调整 `SKILL.md` 的 frontmatter：补充 `license` 与 `compatibility` 说明；正文保持原稿内容。
- 将下载压缩包中的 `lean-muscle-guide/` 包装层去掉，改为仓库根目录即技能目录，便于客户端直接加载。
