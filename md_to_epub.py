#!/usr/bin/env python3
"""
将 Markdown 文件转换为 EPUB 格式
用法: python md_to_epub.py <markdown文件>
"""

import sys
import os
from pathlib import Path

try:
    import ebooklib
    from ebooklib import epub
except ImportError:
    print("正在安装 ebooklib...")
    os.system("pip install ebooklib")
    from ebooklib import epub

try:
    import markdown
except ImportError:
    print("正在安装 markdown...")
    os.system("pip install markdown")
    import markdown


def md_to_epub(md_file_path):
    """将 Markdown 文件转换为 EPUB"""
    md_path = Path(md_file_path)

    if not md_path.exists():
        print(f"错误: 文件 '{md_file_path}' 不存在")
        return False

    if md_path.suffix.lower() != '.md':
        print(f"警告: 文件 '{md_file_path}' 不是 .md 文件")
        return False

    # 读取 markdown 内容
    with open(md_path, 'r', encoding='utf-8') as f:
        md_content = f.read()

    # 转换 markdown 为 HTML，启用扩展支持表格和 HTML 标签
    html_content = markdown.markdown(
        md_content,
        extensions=[
            'tables',           # 支持 markdown 表格语法
            'nl2br',            # 换行转 <br>
            'sane_lists',       # 更好的列表支持
            'extra',            # 额外功能
            'attr_list',        # 支持属性列表
        ]
    )

    # 创建 EPUB 书籍
    book = epub.EpubBook()

    # 设置元数据
    book.set_identifier(str(md_path.stem))
    book.set_title(md_path.stem)
    book.set_language('zh-CN')

    # 添加 CSS 样式
    style = '''
@namespace epub "http://www.idpf.org/2007/ops";
body {
    font-family: "Noto Serif SC", "Source Han Serif CN", serif;
    line-height: 1.8;
    margin: 1em;
    padding: 1em;
}
h1, h2, h3, h4, h5, h6 {
    margin-top: 1em;
    margin-bottom: 0.5em;
    font-weight: bold;
}
h1 { font-size: 1.8em; }
h2 { font-size: 1.5em; }
h3 { font-size: 1.3em; }
p { margin: 0.5em 0; }
code {
    background-color: #f4f4f4;
    padding: 0.2em 0.4em;
    border-radius: 3px;
    font-family: monospace;
}
pre {
    background-color: #f4f4f4;
    padding: 1em;
    border-radius: 5px;
    overflow-x: auto;
}
pre code {
    background-color: transparent;
    padding: 0;
}
table {
    border-collapse: collapse;
    width: 100%;
    margin: 1em 0;
    font-size: 0.95em;
}
table th, table td {
    border: 1px solid #ddd;
    padding: 0.5em 0.8em;
    text-align: left;
    vertical-align: top;
}
table th {
    background-color: #f0f0f0;
    font-weight: bold;
}
table tr:nth-child(even) {
    background-color: #f9f9f9;
}
blockquote {
    border-left: 4px solid #ddd;
    padding-left: 1em;
    margin-left: 0;
    color: #666;
}
ul, ol {
    padding-left: 2em;
}
li {
    margin: 0.3em 0;
}
img {
    max-width: 100%;
    height: auto;
}
'''
    nav_css = epub.EpubItem(
        uid="style_nav",
        file_name="style/nav.css",
        media_type="text/css",
        content=style
    )
    book.add_item(nav_css)

    # 创建章节
    chapter = epub.EpubHtml(title=md_path.stem, file_name='chapter_1.xhtml', lang='zh-CN')
    chapter.content = f'<h1>{md_path.stem}</h1>{html_content}'
    chapter.add_item(nav_css)

    # 添加章节到书籍
    book.add_item(chapter)

    # 设置目录
    book.toc = (chapter,)

    # 添加导航文件
    book.add_item(epub.EpubNcx())
    book.add_item(epub.EpubNav())

    # 设置书脊
    book.spine = ['nav', chapter]

    # 写入 EPUB 文件
    epub_path = md_path.with_suffix('.epub')
    epub.write_epub(str(epub_path), book, {})

    print(f"✓ 转换成功: {epub_path}")
    return True


def process_path(input_path):
    """处理输入路径（文件或目录）"""
    path = Path(input_path)

    if not path.exists():
        print(f"错误: 路径 '{input_path}' 不存在")
        return False

    if path.is_file():
        # 处理单个文件
        return md_to_epub(str(path))
    elif path.is_dir():
        # 处理目录：查找所有 .md 文件
        md_files = list(path.glob('*.md'))
        if not md_files:
            print(f"目录 '{input_path}' 中没有找到 .md 文件")
            return False

        print(f"找到 {len(md_files)} 个 Markdown 文件")
        success_count = 0
        for md_file in md_files:
            if md_to_epub(str(md_file)):
                success_count += 1

        print(f"\n转换完成: {success_count}/{len(md_files)} 成功")
        return success_count == len(md_files)

    print(f"错误: '{input_path}' 既不是文件也不是目录")
    return False


if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("用法: python md_to_epub.py <markdown文件或目录>")
        sys.exit(1)

    input_path = sys.argv[1]
    process_path(input_path)
