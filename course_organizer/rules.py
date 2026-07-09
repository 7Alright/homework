"""课程资料分类规则"""
from pathlib import Path

HOMEWORK_KEYWORDS = ["作业", "练习", "实验", "任务"]

EXTENSION_RULES = {
    ".ppt": "slides", ".pptx": "slides", ".key": "slides",
    ".py": "code", ".ipynb": "code", ".c": "code", ".cpp": "code", ".java": "code",
    ".csv": "data", ".xlsx": "data", ".json": "data",
    ".pdf": "documents", ".doc": "documents", ".docx": "documents",
    ".txt": "documents", ".md": "documents",
    ".png": "images", ".jpg": "images", ".jpeg": "images", ".gif": "images",
}

CATEGORY_NAMES = {
    "homework": "作业", "slides": "课件", "code": "代码",
    "data": "数据", "documents": "文档", "images": "图片", "others": "其他",
}


def classify(filename):
    stem = Path(filename).stem
    suffix = Path(filename).suffix.lower()
    for kw in HOMEWORK_KEYWORDS:
        if kw in stem:
            return "homework"
    return EXTENSION_RULES.get(suffix, "others")
