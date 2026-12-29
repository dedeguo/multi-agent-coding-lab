# 001 · 课程作业看板实验档案

[案例说明](../../cases/001-course-board/README.md) · [实验方法](../../docs/methodology/README.md) · [记录模板](../../evaluation/run-template.md)

## 2026-12-29 探索性实验

- [原实验报告（Markdown 整理版）](pilot/2026-12-29-t3-code/report.md)
- [从报告提取的时间戳](pilot/2026-12-29-t3-code/timeline.json)
- [团队配置记录](../../configs/teams/course-board-pilot.yaml)

这次运行采用 T3 Code 跨模型委派。报告中的 A、B、C 分别指后端、前端和测试子任务。原项目源代码与日志未一同归档，当前不能从本仓库检出原报告中的基线提交。

## 复算耗时

在仓库根目录使用 Python 3.9 或更高版本运行，无需额外依赖。

```sh
python scripts/timeline.py experiments/001-course-board/pilot/2026-12-29-t3-code/timeline.json
```

| 计算项 | 预期值 |
| --- | ---: |
| 子任务运行窗口 | 279.222 秒 |
| 全部子任务同时运行 | 240.602 秒 |
| 审查及整合 | 676.371 秒 |
| 第二阶段至最终验收 | 1,335.645 秒 |
| 第二阶段至报告记录 | 1,549.961 秒 |

脚本使用每个子任务的开始、完成时刻计算区间，包含命令执行和等待。它不调用模型，也不重跑业务测试。

## 正式对照

正式实验从 `round-01/` 起按轮次追加。统一输入和验收集确定前，探索性结果不计入正式组别的中位耗时。
