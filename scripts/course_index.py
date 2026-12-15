"""Prepare one line for learners and a full local CSV from one course outline."""
import argparse
import csv
import io
import math
from pathlib import Path
import re

SUFFIX = "-课程提纲.txt"
HEADER = ("课程名称", "课程时长", "主题", "开始时间", "知识点")
TIMED = re.compile(r"(\*)?(?:(\d+):)?([0-5]?\d):([0-5]\d)\s+(.+)")


def clock(seconds):
    h, rest = divmod(int(seconds), 3600)
    m, s = divmod(rest, 60)
    return f"{h:02}:{m:02}:{s:02}"


def safe(text):
    return "'" + text if text.startswith(("=", "+", "-", "@")) else text


def parse(path, duration):
    overview, points = [], []
    section, last = "", -1
    for line_no, line in enumerate(path.read_text(encoding="utf-8-sig").splitlines(), 1):
        line = line.strip()
        if not line:
            continue
        group = re.fullmatch(r"【([^【】]+)】", line)
        if group:
            section = group[1].strip()
            if not section:
                raise ValueError(f"第 {line_no} 行主题为空")
            continue
        item = TIMED.fullmatch(line)
        if not section:
            if item or line.startswith(("- ", "*", "【")):
                raise ValueError(f"第 {line_no} 行之前缺少主题")
            overview.append(line)
            continue
        if item:
            star, hour, minute, second, title = item.groups()
            start = int(hour or 0) * 3600 + int(minute) * 60 + int(second)
            if start <= last or (duration is not None and start >= duration):
                raise ValueError(f"第 {line_no} 行时间未递增或超出成片")
            last = start
        elif line.startswith("- "):
            star, start, title = None, None, line[2:]
        else:
            raise ValueError(f"第 {line_no} 行需写时间和知识点，或用 - 标记未定位项")
        topic, sep, label = title.partition("|")
        topic = topic.strip()
        label = label.strip() if sep else topic
        if not topic or not label or any(ch in label for ch in "|【】"):
            raise ValueError(f"第 {line_no} 行请核对知识点和短标题")
        points.append((section, start, topic, label, bool(star)))
    if not overview or not points:
        raise ValueError("需要课程概述、【主题】和知识点")
    return " ".join(overview), points


def save(path, data):
    # Preserve prior versions. Re-running the same outline reuses its output.
    for n in range(1, 1000):
        out = path if n == 1 else path.with_name(f"{path.stem}-v{n}{path.suffix}")
        try:
            with out.open("xb") as fp:
                fp.write(data)
        except FileExistsError:
            if out.is_symlink() or not out.is_file() or out.read_bytes() != data:
                continue
        if out.read_bytes() != data:
            raise OSError(f"{out.name} 写入校验失败")
        return out
    raise FileExistsError("同名文件过多，请核对目录")


def build(path, out_dir, duration=None, full=False):
    if not path.name.endswith(SUFFIX) or not path.name[:-len(SUFFIX)].strip():
        raise ValueError("提纲文件名应为 <课程名称>-课程提纲.txt")
    if duration is not None and (not math.isfinite(duration) or duration <= 0):
        raise ValueError("课程时长必须为正数")
    name = path.name[:-len(SUFFIX)]
    total = clock(round(duration)) if duration is not None else ""
    intro, points = parse(path, duration)
    hours = (duration or 0) >= 3600 or any((p[1] or 0) >= 3600 for p in points)
    stream = io.StringIO(newline="")
    writer = csv.writer(stream)
    writer.writerow(HEADER)
    nav = []
    timed = 0
    for section, start, topic, label, star in points:
        stamp = "" if start is None else clock(start)
        writer.writerow((safe(name), total, safe(section), stamp, safe(topic)))
        if start is None:
            continue
        timed += 1
        if full or star:
            nav.append(f"【{stamp if hours else stamp[3:]}】{label}")
    if timed and not nav:
        raise ValueError("请用 * 选出重点时间，完整导航使用 --full")
    if nav:
        intro += "　按时间回看" + "　".join(nav)
    else:
        intro += "　主要内容　" + "　".join(dict.fromkeys(p[0] for p in points))
    if len(intro.splitlines()) != 1 or len(list(csv.reader(io.StringIO(stream.getvalue())))) != len(points) + 1:
        raise ValueError("请核对单行简介和留档行数")
    learner = save(out_dir / f"{name}-课程简介.txt", intro.encode("utf-8"))
    archive = save(out_dir / f"{name}-审阅留档.csv", stream.getvalue().encode("utf-8-sig"))
    print(f"导航 {len(nav)} 项 | 全部留档 {len(points)} 项 | 未定位 {len(points)-timed} 项")
    print(learner, archive, sep="\n")
    return learner, archive


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("outline", type=Path)
    parser.add_argument("--out-dir", required=True, type=Path, help="原课程目录")
    parser.add_argument("--duration", type=float, help="成片秒数，未知可省略")
    parser.add_argument("--full", action="store_true", help="学员导航保留全部已定位条目")
    args = parser.parse_args()
    try:
        build(args.outline, args.out_dir, args.duration, args.full)
    except (OSError, ValueError) as error:
        parser.error(str(error))
