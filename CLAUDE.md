# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## 项目概述

证券考试学习资料文档处理工具集。本项目包含从 Word 文档提取内容、清理 Markdown 格式、以及转换为 EPUB 电子书的工具。

## 工具脚本

### md_cleaner.py - Markdown 清理工具

清理从 Word 文档转换来的 Markdown 文件，处理以下问题：
- 删除以 `#` 开头且包含 "第 xx 页" 格式的页眉行
- 合并连续多个空行为单个空行
- 将 `$ \textcircled{n} $` 格式转换为纯数字 `n`

```bash
# 清理单个文件
python md_cleaner.py 文件名.md

# 清理整个目录
python md_cleaner.py 目录路径
```

### md_to_epub.py - Markdown 转 EPUB 工具

将 Markdown 文件转换为 EPUB 电子书格式，支持：
- 表格、列表、代码块等 Markdown 扩展语法
- 中文字体优化（Noto Serif SC、思源宋体）
- 适配中文排版的 CSS 样式

依赖库（自动安装）：
- `ebooklib` - EPUB 文件生成
- `markdown` - Markdown 解析

```bash
# 转换单个文件
python md_to_epub.py 文件名.md

# 批量转换目录
python md_to_epub.py 目录路径
```

## 文档来源

- `证券市场基本法律法规.docx` - 拆分为 5 个章节 MD 文件
- `金融市场基础知识.docx` - 拆分为 5 个主题 MD 文件

文档内容包含大量表格和公式，转换时需保持格式完整性。
