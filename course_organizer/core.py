"""核心逻辑：扫描、生成计划、执行整理"""
import shutil
from pathlib import Path
from .rules import classify, CATEGORY_NAMES


def scan_files(source_dir):
    source = Path(source_dir)
    files = []
    for f in source.iterdir():
        if f.is_file():
            files.append(f)
    return sorted(files)


def build_plan(source_dir, target_dir):
    source = Path(source_dir)
    target = Path(target_dir)
    files = scan_files(source_dir)
    plan = []

    for f in files:
        category = classify(f.name)
        dest_dir = target / category
        dest_path = dest_dir / f.name

        counter = 1
        original_dest = dest_path
        while dest_path.exists():
            stem = original_dest.stem
            suffix = original_dest.suffix
            dest_path = dest_dir / f"{stem}_{counter}{suffix}"
            counter += 1

        plan.append({
            "source": f,
            "dest": dest_path,
            "category": category,
        })

    return plan


def execute_plan(plan, target_dir, dry_run=False, mode="copy"):
    target = Path(target_dir)
    stats = {}

    for item in plan:
        cat = item["category"]
        stats[cat] = stats.get(cat, 0) + 1
        dest_dir = item["dest"].parent
        dest_dir.mkdir(parents=True, exist_ok=True)

        if not dry_run:
            if mode == "move":
                shutil.move(str(item["source"]), str(item["dest"]))
            else:
                shutil.copy2(str(item["source"]), str(item["dest"]))

    return stats


def generate_report(plan, target_dir, stats, mode):
    target = Path(target_dir)
    report_path = target / "整理报告.txt"
    mode_text = "移动" if mode == "move" else "复制"

    lines = []
    lines.append("=" * 50)
    lines.append("课程资料整理报告")
    lines.append("=" * 50)
    lines.append(f"操作方式: {mode_text}")
    lines.append(f"整理文件数: {len(plan)}")
    lines.append("")

    lines.append("--- 分类统计 ---")
    for cat, count in stats.items():
        lines.append(f"  {CATEGORY_NAMES.get(cat, cat)}: {count} 个")
    lines.append("")

    lines.append("--- 文件明细 ---")
    for item in plan:
        src_name = item["source"].name
        dest_rel = item["dest"].relative_to(target)
        cat_name = CATEGORY_NAMES.get(item["category"], item["category"])
        lines.append(f"  [{cat_name}] {src_name} -> {dest_rel}")

    report_content = "\n".join(lines) + "\n"
    report_path.write_text(report_content, encoding="utf-8")
    return report_path


def run(source_dir, target_dir, dry_run=False, mode="copy"):
    plan = build_plan(source_dir, target_dir)

    if dry_run:
        print("=" * 50)
        print("DRY-RUN 模式：仅预览，不执行实际操作")
        print("=" * 50)
        print(f"源目录: {source_dir}")
        print(f"目标目录: {target_dir}")
        print(f"操作方式: {'移动' if mode == 'move' else '复制'}")
        print(f"文件总数: {len(plan)}")
        print()

        for item in plan:
            cat_name = CATEGORY_NAMES.get(item["category"], item["category"])
            print(f"  [{cat_name}] {item['source'].name} -> {item['dest'].relative_to(target_dir)}")

        print()
        print("以上为预览，未执行任何文件操作。")
        return

    stats = execute_plan(plan, target_dir, dry_run=False, mode=mode)
    report_path = generate_report(plan, target_dir, stats, mode)

    print(f"整理完成！共处理 {len(plan)} 个文件")
    for cat, count in stats.items():
        print(f"  {CATEGORY_NAMES.get(cat, cat)}: {count} 个")
    print(f"报告已生成: {report_path}")
