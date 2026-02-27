#!/usr/bin/env python3
"""
合并所有翻译章节到最终完整版
包含图片引用
"""

import os
import re

translations_dir = "/home/yunqi/repos/demo-translate-a-book/translations"
output_file = "/home/yunqi/repos/demo-translate-a-book/经济生活的社会学_最终完整版_v2.md"

# 定义章节顺序和文件
chapters = [
    # 导言
    ("00_introduction_zh.md", "导言"),
    # 第一部分
    ("ch01_polanyi_zh.md", "第一章"),
    ("ch02_granovetter_zh.md", "第二章"),
    ("ch03_granovetter_zh.md", "第三章"),
    ("ch04_swedberg_zh.md", "第四章"),
    ("ch05_bourdieu_zh.md", "第五章"),
    ("ch06_portes_zh.md", "第六章"),
    # 第二部分
    ("ch07_geertz_zh.md", "第七章"),
    ("ch08_zelizer_zh.md", "第八章"),
    ("ch09_quinn_zh.md", "第九章"),
    ("ch10_bridges_nelson_zh.md", "第十章"),
    ("ch11_macaulay_zh.md", "第十一章"),
    ("ch12_uzzi_zh.md", "第十二章"),
    ("ch13_carruthers_zh.md", "第十三章"),
    ("ch14_mackenzie_zh.md", "第十四章"),
    # 第三部分 - 从03_part_three_zh.md提取
    ("03_part_three_zh.md", "第三部分"),
    # 第四部分 - 第20-21章从04_part_four_zh.md提取
    ("04_part_four_zh.md", "第四部分前两章"),
    # 第四部分 - 已单独翻译的第22-25章
    ("ch22_streeck_zh.md", "第二十二章"),
    ("ch23_dore_zh.md", "第二十三章"),
    ("ch24_biggart_zh.md", "第二十四章"),
    ("ch25_walder_zh.md", "第二十五章"),
    # 索引
    ("05_index_zh.md", "索引"),
]

# 图片映射 - 根据目录中的图表列表
figure_mapping = {
    "ch04_swedberg_zh.md": [
        ("Figure 4.1: 经济过程视图", "fig4_1.png"),
        ("Figure 4.2: 家计经济与营利经济", "fig4_2.png"),
        ("Figure 4.3: 韦伯经济行动基本模型", "fig4_3.png"),
    ],
    "ch06_portes_zh.md": [
        ("Figure 6.1: 社会资本类型与特征", "fig6_1.png"),
    ],
    "ch09_quinn_zh.md": [
        ("Figure 9.1: 人寿结算行业结构", "fig9_1.png"),
        ("Figure 9.2: 人寿保险制度作为透镜", "fig9_2.png"),
    ],
    "ch12_uzzi_zh.md": [
        ("Figure 12.1: 服装业典型企业间网络", "fig12_1.png"),
        ("Figure 12.2: 网络结构与嵌入性", "fig12_2.png"),
        ("Figure 12.3: 嵌入性的前因与后果", "fig12_3.png"),
    ],
    "ch14_mackenzie_zh.md": [
        ("Figure 14.1: CBOE S&P 500指数期权波动率偏斜", "fig14_1.png"),
        ("Figure 14.2: 概率分布的中位数偏度和峰度", "fig14_2.png"),
    ],
}

def read_file(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        return f.read()

def extract_part_three(filepath):
    """从03_part_three_zh.md提取第15-19章"""
    content = read_file(filepath)
    # 添加部分标题
    result = "\n\n---\n\n# 第三部分：企业与产业社会学\n\n"
    result += "**PART THREE: The Sociology of Firms and Industries**\n\n---\n\n"
    result += content
    return result

def extract_part_four_first(filepath):
    """从04_part_four_zh.md提取第20-21章"""
    content = read_file(filepath)
    # 添加部分标题
    result = "\n\n---\n\n# 第四部分：比较与历史经济社会学\n\n"
    result += "**PART FOUR: Comparative and Historical Economic Sociology**\n\n---\n\n"

    # 找到第二十二章开始的位置并截断
    match = re.search(r'## 第二十二章', content)
    if match:
        result += content[:match.start()]
    else:
        result += content
    return result

def insert_figures(content, filename):
    """在适当位置插入图片引用"""
    basename = os.path.basename(filename)
    if basename not in figure_mapping:
        return content

    figures = figure_mapping[basename]
    for fig_desc, fig_file in figures:
        # 在相关段落之后插入图片
        fig_markdown = f"\n\n![{fig_desc}](images/{fig_file})\n\n*{fig_desc}*\n\n"
        # 简单地追加到文件末尾（实际应用中可能需要更精确的定位）
        content += fig_markdown

    return content

def main():
    print("开始合并翻译文件...")

    # 创建输出文件
    with open(output_file, 'w', encoding='utf-8') as f:
        # 写入标题页
        f.write("""# 经济生活的社会学

## The Sociology of Economic Life (Third Edition)

**编者：理查德·斯威德伯格 (Richard Swedberg)、马克·格兰诺维特 (Mark Granovetter)**

---

### 基本信息

- **原书名**：The Sociology of Economic Life
- **版本**：第三版 (2011)
- **出版社**：Westview Press
- **页数**：588页
- **中文翻译日期**：2026年2月

### 内容简介

本书是经济社会学领域的经典教科书，汇集了该领域最重要的理论文献。第三版包含了25章内容，涵盖经济社会学的基础概念、市场社会学、企业与产业社会学，以及比较历史经济社会学。

---

""")

        # 处理每个章节
        for filename, chapter_name in chapters:
            filepath = os.path.join(translations_dir, filename)

            if not os.path.exists(filepath):
                print(f"警告: 文件不存在 - {filepath}")
                continue

            print(f"处理: {chapter_name} ({filename})")

            if filename == "03_part_three_zh.md":
                content = extract_part_three(filepath)
            elif filename == "04_part_four_zh.md":
                content = extract_part_four_first(filepath)
            else:
                content = read_file(filepath)

            # 插入图片（如果有的话）
            content = insert_figures(content, filename)

            # 添加分隔符
            f.write("\n\n---\n\n")
            f.write(content)

        print(f"\n合并完成! 输出文件: {output_file}")

if __name__ == "__main__":
    main()
