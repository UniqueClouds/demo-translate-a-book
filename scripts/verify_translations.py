#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
from pathlib import Path

def verify_translations():
    """Verify that all chapter translations are created and properly formatted"""

    translations_dir = Path("/home/yunqi/repos/demo-translate-a-book/translations")

    # Expected files
    expected_files = [
        "ch22_streeck_zh.md",
        "ch23_dore_zh.md",
        "ch24_biggart_zh.md",
        "ch25_walder_zh.md"
    ]

    print("=== 翻译文件验证 ===\n")

    # Check each file
    for filename in expected_files:
        filepath = translations_dir / filename

        if filepath.exists():
            print(f"✓ {filename} - 已创建")

            # Check file size
            size = filepath.stat().st_size
            if size > 1000:  # Reasonable size for a chapter translation
                print(f"  - 文件大小: {size:,} 字节")
            else:
                print(f"  - 警告: 文件可能过小 ({size:,} 字节)")

            # Check if it has markdown headers
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()
                if '# 第22章' in content or '# 第23章' in content or '# 第24章' in content or '# 第25章' in content:
                    print(f"  - 包含章节标题 ✓")
                else:
                    print(f"  - 警告: 未找到章节标题")

                # Check for image references
                if 'images/fig' in content:
                    print(f"  - 包含图片引用 ✓")
                else:
                    print(f"  - 警告: 未找到图片引用")
        else:
            print(f"✗ {filename} - 未找到")

        print()

    # List all files in translations directory
    print("\n=== translations/ 目录中的所有文件 ===")
    all_files = sorted([f.name for f in translations_dir.glob("*.md")])
    for f in all_files:
        print(f"  - {f}")

    # Check images
    print("\n=== 图片文件检查 ===")
    images_dir = Path("/home/yunqi/repos/demo-translate-a-book/images")
    image_files = sorted([f.name for f in images_dir.glob("fig*.png")])
    print(f"找到 {len(image_files)} 个图片文件:")
    for f in image_files:
        print(f"  - {f}")

if __name__ == "__main__":
    verify_translations()