# 课程资料整理器

一个 Python 命令行工具，用于自动将课程资料按类型分类整理到对应文件夹中。

## 功能

- 按文件名关键字（作业、练习、实验、任务）优先分入 homework
- 按文件后缀自动分类（课件/代码/数据/文档/图片/其他）
- `--dry-run` 预览模式，安全预览不实际操作
- `--mode move` 支持移动文件
- 自动处理重名文件（添加 `_1`、`_2` 后缀）
- 生成整理报告

## 项目结构

```
02_course_materials_organizer/
  main.py                  # 命令行入口
  README.md
  题目与要求.md
  course_organizer/
    __init__.py
    core.py                # 核心逻辑
    rules.py               # 分类规则
  sample_materials/        # 示例资料
```

## 使用方法

```bash
# 预览整理计划
python main.py --source sample_materials --target organized_materials --dry-run

# 执行复制整理
python main.py --source sample_materials --target organized_materials

# 移动模式
python main.py --source sample_materials --target organized_materials --mode move
```

## 运行示例

### 1. 预览模式

```
python main.py --source sample_materials --target organized_materials --dry-run
```

输出：

```
==================================================
DRY-RUN 模式：仅预览，不执行实际操作
==================================================
源目录: sample_materials
目标目录: organized_materials
操作方式: 复制
文件总数: 9

  [作业] NumPy数组练习.ipynb -> homework\NumPy数组练习.ipynb
  [作业] Python第01讲_作业说明.pdf -> homework\Python第01讲_作业说明.pdf
  [课件] Python第01讲_基础语法.pptx -> slides\Python第01讲_基础语法.pptx
  [代码] Python第01讲_课堂代码.py -> code\Python第01讲_课堂代码.py
  [文档] 学生问题记录.md -> documents\学生问题记录.md
  [数据] 成绩样例.csv -> data\成绩样例.csv
  [图片] 截图_环境配置.png -> images\截图_环境配置.png
  [其他] 未分类文件.xyz -> others\未分类文件.xyz
  [文档] 课程通知.txt -> documents\课程通知.txt

以上为预览，未执行任何文件操作。
```

### 2. 实际整理

```
python main.py --source sample_materials --target organized_materials
```

整理后目录结构：

```
organized_materials/
  code/
    Python第01讲_课堂代码.py
  data/
    成绩样例.csv
  documents/
    学生问题记录.md
    课程通知.txt
  homework/
    NumPy数组练习.ipynb
    Python第01讲_作业说明.pdf
  images/
    截图_环境配置.png
  others/
    未分类文件.xyz
  slides/
    Python第01讲_基础语法.pptx
  整理报告.txt
```

## 这个程序体现了 Python 的哪些作用

1. **快速编写自动化脚本**：几十行代码就完成了文件批量整理，如果用其他语言实现会复杂很多。
2. **擅长处理文件和路径**：`pathlib.Path` 让路径操作直观安全，比字符串拼接更可靠。
3. **用字典组织规则**：后缀到分类的映射用 `dict` 存储，新增分类只需加一行，清晰易懂。
4. **命令行参数让程序更灵活**：`argparse` 让同一程序支持预览/执行、复制/移动等多种模式。
5. **模块化拆分**：规则（rules.py）、逻辑（core.py）、入口（main.py）分离，各司其职。
