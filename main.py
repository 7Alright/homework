"""课程资料整理器 - 命令行入口"""
import argparse
from course_organizer.core import run


def main():
    parser = argparse.ArgumentParser(description="课程资料整理器")
    parser.add_argument("--source", required=True, help="原始资料目录")
    parser.add_argument("--target", required=True, help="整理后目标目录")
    parser.add_argument("--dry-run", action="store_true", help="预览模式，不执行实际操作")
    parser.add_argument("--mode", choices=["copy", "move"], default="copy", help="操作模式（默认copy）")
    args = parser.parse_args()

    run(args.source, args.target, dry_run=args.dry_run, mode=args.mode)


if __name__ == "__main__":
    main()
