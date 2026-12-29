"""从归档时间戳复算一次多智能体实验的耗时。仅使用 Python 标准库。"""

import argparse
import json
from datetime import datetime, timedelta
from pathlib import Path


def timestamp(value):
    instant = datetime.fromisoformat(value)
    if instant.utcoffset() is None:
        raise ValueError(f"缺少时区：{value}")
    return instant


def measure(data):
    start, review, end, report = (
        timestamp(data[key]) for key in (
            "phase_started", "review_started", "acceptance_finished", "report_recorded"
        )
    )
    if not start <= review <= end <= report:
        raise ValueError("主线程时间顺序有误")
    if not data["tasks"]:
        raise ValueError("至少需要一条子任务记录")
    starts, finishes = [], []
    for task in data["tasks"]:
        sent, begin, finish = (timestamp(task[k]) for k in ("requested", "started", "completed"))
        if not start <= sent <= begin <= finish <= end:
            raise ValueError(f"子任务时间顺序或范围有误：{task['role']}")
        starts.append(begin)
        finishes.append(finish)
    return {
        "子任务运行窗口": max(finishes) - min(starts),
        "全部子任务同时运行": max(timedelta(), min(finishes) - max(starts)),
        "审查及整合": end - review,
        "第二阶段至最终验收": end - start,
        "第二阶段至报告记录": report - start,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("timeline", type=Path, help="带时区时间戳的 timeline.json")
    args = parser.parse_args()
    try:
        data = json.loads(args.timeline.read_text(encoding="utf-8"))
        durations = measure(data)
    except (KeyError, TypeError, ValueError, OSError) as exc:
        parser.error(str(exc))
    for label, duration in durations.items():
        print(f"{label}  {duration.total_seconds():.3f} 秒")


if __name__ == "__main__":
    main()
