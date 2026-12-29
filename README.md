# Multi-Agent Coding Lab · 多智能体协作编程实验室

同一项开发任务，交给一个 Codex、多个原生子智能体，或由 T3 Code 调度不同模型，哪种方式能更快通过验收？这个仓库用相同的项目起点和验收标准，记录每种方式的耗时、交付质量、资源消耗与人工干预。

[阅读首份实验报告](experiments/001-course-board/pilot/2026-12-29-t3-code/report.md) · [查看实验设计](docs/methodology/README.md) · [复制记录模板](evaluation/run-template.md)

## 首次实验发现

2026 年 12 月 29 日，课程作业看板的后端、前端和接口测试分别由 Grok 4.7、Kimi-K3.2-Flash 和 Hy4.1 flash 完成。三个子任务使用独立 Git 工作树，合并时没有文件冲突。首次合并通过 23 项测试，补充回归用例后通过 25 项。

| 观察窗口 | 实测耗时 |
| --- | ---: |
| 最早子任务启动至最后一个子任务完成 | 4 分 39.222 秒 |
| 其中，三个子任务同时运行 | 4 分 0.602 秒 |
| 主线程审查、合并、修复及验收 | 11 分 16.371 秒 |
| 第二阶段开始至最终验收 | **22 分 15.645 秒** |
| 第二阶段开始至报告记录 | 25 分 49.961 秒 |

**下次最值得测的是集成耗时。** 三个子任务的结束时间只相差约 21 秒，主线程审查及整合却花了 11 分多钟。表中各行有重叠，不能相加。本次缺少单智能体对照及计费数据，暂时无法判断项目整体提速或成本变化。

[完整时间线和缺陷修复记录](experiments/001-course-board/pilot/2026-12-29-t3-code/report.md) · [实验档案](experiments/001-course-board/README.md) · [团队配置记录](configs/teams/course-board-pilot.yaml)

### 本地复算耗时

克隆仓库后，在根目录运行以下命令。需要 Python 3.9+，只读取已归档的时间戳，无需模型账号。

```sh
python scripts/timeline.py experiments/001-course-board/pilot/2026-12-29-t3-code/timeline.json
```

## 选择案例

| 案例 | 适合观察的问题 | 当前状态 |
| --- | --- | --- |
| [001 课程作业看板](cases/001-course-board/README.md) | 有统一接口契约时，前后端与测试能并行到什么程度？ | 已归档探索性实验，原工程待补充 |
| [002 Todo List](cases/002-todo-list/README.md) | 小任务的拆分与合并会花掉多少时间？ | 案例草案 |
| [003 图书管理系统](cases/003-library-system/README.md) | 借还书和库存共享业务规则时，怎样减少返工？ | 案例草案 |

## 选择开发模式

| 组别 | 开发模式 | 对照目的 |
| --- | --- | --- |
| A | 单个 Codex 独立开发 | 建立耗时与质量基准 |
| B | Codex 原生多智能体 | 观察原生任务委派的影响 |
| C | T3 Code 跨模型协作 | 观察不同模型分工的效果 |
| D（可选） | T3 Code 同模型协作 | 辅助区分编排方式和模型组合的影响 |

正式对照组目前均待测。首次探索性实验单独收录在 `pilot/` 中。报告里的 A、B、C 指三个子任务，与表中的实验组编号含义不同。

## 如何开展一轮对照

1. **固定输入。** 选定一个案例，准备同一份需求、初始提交、测试数据和独立验收用例。当前仓库收录实验说明和记录，尚未包含可直接启动的业务工程。
2. **隔离环境。** 为每组准备独立工作区和新会话，只提供该组所需的输入。记录工具版本、模型、推理强度、可用权限和缓存状态。
3. **下达任务。** 组合[公共任务说明](prompts/common/task.md)、[角色分工](prompts/roles/README.md)和[分组指令](prompts/workflows/README.md)。保留实际发送的提示词。
4. **统一验收。** 从下达任务计时到统一验收结束。记录失败、重试、人工介入与成本。报告整理时间单列。
5. **归档结果。** 将[单次记录模板](evaluation/run-template.md)复制到 `experiments/<案例>/round-01/<组别>/report.md`，多轮结果汇总至 [reports](reports/README.md)。

## 仓库导航

| 目录 | 内容 |
| --- | --- |
| [docs/tools](docs/tools/README.md) · [docs/methodology](docs/methodology/README.md) | 工具记录、实验设计与计时口径 |
| [cases](cases/) | 各案例的目标、约束与验收范围 |
| [strategies](strategies/README.md) · [configs/teams](configs/teams/) | 协作策略和团队组合 |
| [prompts/common](prompts/common/) · [roles](prompts/roles/) · [workflows](prompts/workflows/) | 公共提示词、角色职责与调度流程 |
| [experiments](experiments/) · [evaluation](evaluation/) | 每次实验的证据与记录模板 |
| [scripts](scripts/) · [reports](reports/README.md) | 辅助脚本与跨轮对比 |

维护仓库前请阅读 [AGENTS.md](AGENTS.md)。本地工作区、私有配置和未脱敏日志不提交到仓库。
