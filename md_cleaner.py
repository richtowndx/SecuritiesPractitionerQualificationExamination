#!/usr/bin/env python3
"""
Markdown 文件清理工具
功能：
1. 删除以 # 开头且包含 "第 xx 页" 格式的行
2. 删除连续多个空行
3. 将 $ \textcircled{n} $ 转换为 n
"""

import re
import sys
import os
from pathlib import Path

def process_file(filename):
    """处理指定的 markdown 文件"""
    # 读取文件
    with open(filename, 'r', encoding='utf-8') as f:
        lines = f.readlines()

    # 1. 删除以 # 开头，包含 '第' '页'，中间是数字的行
    pattern_page = re.compile(r'^#+\s*第\s*\d+\s*页')
    lines = [line for line in lines if not pattern_page.match(line)]

    # 2. 删除连续两个及多个空行（只保留一个空行）
    cleaned_lines = []
    prev_empty = False
    for line in lines:
        is_empty = line.strip() == ''
        if is_empty:
            if not prev_empty:
                cleaned_lines.append(line)
            prev_empty = True
        else:
            cleaned_lines.append(line)
            prev_empty = False

    # 3. 转换 $ \textcircled{n} $ -> n
    pattern_circled = re.compile(r'\$\\textcircled\{(\d+)\}\$')
    final_lines = []
    for line in cleaned_lines:
        new_line = pattern_circled.sub(r'\1', line)
        final_lines.append(new_line)

    # 回写到原文件
    with open(filename, 'w', encoding='utf-8') as f:
        f.writelines(final_lines)

    print(f"处理完成: {filename}")
    print(f"  原始行数: {len(lines)}")
    print(f"  处理后行数: {len(final_lines)}")

def process_directory(directory):
    """处理目录下所有 .md 文件"""
    path = Path(directory)
    md_files = list(path.glob('*.md'))
    if not md_files:
        print(f"目录 {directory} 下没有找到 .md 文件")
        return

    print(f"找到 {len(md_files)} 个 .md 文件")
    for i, md_file in enumerate(md_files, 1):
        print(f"\n[{i}/{len(md_files)}] ", end='')
        process_file(str(md_file))

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("用法: python md_cleaner.py <文件名或目录>")
        sys.exit(1)

    target = sys.argv[1]
    path = Path(target)

    if not path.exists():
        print(f"错误: {target} 不存在")
        sys.exit(1)

    if path.is_file():
        # 处理单个文件
        process_file(target)
    elif path.is_dir():
        # 处理目录下所有 .md 文件
        process_directory(target)
    else:
        print(f"错误: {target} 既不是文件也不是目录")
        sys.exit(1)
