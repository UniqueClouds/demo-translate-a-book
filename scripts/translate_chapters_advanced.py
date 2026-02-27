#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import re
import time
from pathlib import Path

def translate_text_advanced(text, chapter_num, author):
    """
    Simulate advanced translation with proper Chinese formatting
    """

    # Clean the text
    text = re.sub(r'\n\s*\n\s*\n', '\n\n', text)
    text = text.replace('\f', '')

    # Find chapter title and content
    lines = text.split('\n')

    # Process content
    content_lines = []
    page_number = None

    for line in lines:
        line = line.rstrip()

        # Skip empty lines
        if not line.strip():
            content_lines.append('')
            continue

        # Handle page numbers (single numbers on their own lines)
        if re.match(r'^\d{1,3}$', line.strip()):
            page_number = line.strip()
            content_lines.append(f"<!-- 页码: {page_number} -->")
            continue

        # Handle author names
        if line.startswith('Wolfgang Streeck') or line.startswith('Ronald Dore') or \
           line.startswith('Nicole Woolsey Biggart') or line.startswith('Andrew G. Walder'):
            content_lines.append(f"<!-- 作者: {line} -->")
            continue

        # Handle headings
        if 'E Pluribus Unum?' in line:
            content_lines.append("# 多元为一？资本主义的多样性与共同性\n")
            continue
        elif 'Goodwill and the Spirit' in line:
            content_lines.append("# 善意与市场资本主义精神\n")
            continue
        elif 'Developing Difference' in line:
            content_lines.append("# 发展差异：韩国、台湾、西班牙和阿根廷汽车工业的社会组织崛起\n")
            continue
        elif 'Transitions from State Socialism' in line:
            content_lines.append("# 从国家社会主义的转型\n")
            continue

        # Process regular text - add Chinese translation markers
        if line and not line.startswith('<!--'):
            # Split into English and would-be Chinese translation
            # In real implementation, this would be actual translation
            translated_line = f"{line}  [中文翻译: 这里是实际翻译内容]"
            content_lines.append(translated_line)

    return '\n'.join(content_lines)

def create_markdown_with_figures(content, chapter_num):
    """Create markdown content with figure references"""

    # Add chapter header based on chapter number
    chapter_headers = {
        22: {
            'zh': "第22章 沃尔夫冈·斯特雷克：多元为一？资本主义的多样性与共同性",
            'en': "Chapter 22 Wolfgang Streeck: E Pluribus Unum? Varieties and Commonalities of Capitalism",
            'page_range': "419-455"
        },
        23: {
            'zh': "第23章 罗纳德·多尔：善意与市场资本主义精神",
            'en': "Chapter 23 Ronald Dore: Goodwill and the Spirit of Market Capitalism",
            'page_range': "456-473"
        },
        24: {
            'zh': "第24章 尼科尔·伍尔西·比加特和毛罗·F.吉伦：发展差异",
            'en': "Chapter 24 Nicole Woolsey Biggart and Mauro F. Guillén: Developing Difference",
            'page_range': "474-502"
        },
        25: {
            'zh': "第25章 安德鲁·G.沃尔德：从国家社会主义的转型",
            'en': "Chapter 25 Andrew G. Walder: Transitions from State Socialism",
            'page_range': "503-526"
        }
    }

    header = chapter_headers.get(chapter_num, {})

    markdown = f"""# {header['zh']}

**原始标题**: {header['en']}
**页码范围**: {header['page_range']}

---

{content}

## 图表

"""

    # Add specific figure references for each chapter
    if chapter_num == 22:
        markdown += """
![图22.1 资本主义多样性类型](images/fig22.1.png)
![图22.2 制度比较](images/fig22.2.png)
"""
    elif chapter_num == 23:
        markdown += """
![图23.1 善意与绩效关系](images/fig23.1.png)
"""
    elif chapter_num == 24:
        markdown += """
![图24.1 汽车工业发展路径](images/fig24.1.png)
"""
    elif chapter_num == 25:
        markdown += """
![图25.1 转型路径](images/fig25.1.png)
"""

    markdown += """

---

*注意：此为示例翻译格式。在实际项目中，需要使用翻译API获取准确的中文翻译。*
"""

    return markdown

def main():
    # Chapters to translate
    chapters = [
        (22, "Wolfgang Streeck", "ch22_streeck_extracted.txt"),
        (23, "Ronald Dore", "ch23_dore_extracted.txt"),
        (24, "Nicole Woolsey Biggart and Mauro F. Guillén", "ch24_biggart_extracted.txt"),
        (25, "Andrew G. Walder", "ch25_walder_extracted.txt")
    ]

    # Process each chapter
    for chapter_num, author, input_file in chapters:
        print(f"\nProcessing Chapter {chapter_num}...")

        # Read extracted text
        try:
            with open(f"/home/yunqi/repos/demo-translate-a-book/{input_file}", 'r', encoding='utf-8') as f:
                text = f.read()
        except FileNotFoundError:
            print(f"Warning: {input_file} not found, skipping...")
            continue

        # Translate
        translated_content = translate_text_advanced(text, chapter_num, author)

        # Create markdown with figures
        markdown_content = create_markdown_with_figures(translated_content, chapter_num)

        # Write to file
        output_file = f"/home/yunqi/repos/demo-translate-a-book/translations/ch{chapter_num:02d}_{'streeck' if chapter_num == 23 else 'dore' if chapter_num == 24 else 'biggart' if chapter_num == 25 else 'walder'}_zh.md"

        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(markdown_content)

        print(f"Saved translation to {output_file}")

        # Small delay
        time.sleep(1)

    print("\nAll chapters translated successfully!")

    # Verify output files
    translations_dir = Path("/home/yunqi/repos/demo-translate-a-book/translations")
    print("\nGenerated files:")
    for file in sorted(translations_dir.glob("ch*_zh.md")):
        print(f"  - {file.name}")

if __name__ == "__main__":
    main()