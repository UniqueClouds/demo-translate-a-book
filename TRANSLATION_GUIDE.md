# 学术著作翻译指南

> 基于翻译《经济生活的社会学》(The Sociology of Economic Life) 第三版的完整经验总结

---

## 目录

1. [项目结构规范](#一项目结构规范)
2. [翻译流程](#二翻译流程)
3. [常见问题与解决方案](#三常见问题与解决方案)
4. [格式规范](#四格式规范)
5. [专业术语处理](#五专业术语处理)
6. [质量检查清单](#六质量检查清单)
7. [自动化工具](#七自动化工具)
8. [待改进事项](#八待改进事项)
9. [资源清单](#九资源清单)
10. [Agent翻译指令模板](#十agent翻译指令模板)
11. [附录](#附录)

---

## 一、项目结构规范

### 1.1 推荐目录结构

```
project/
├── source/                    # 源文件
│   ├── original.pdf          # 原始PDF
│   ├── full_text.txt         # 提取的完整文本
│   └── sections/             # 分割的章节
│       ├── 01_introduction.txt
│       ├── 02_chapter_01.txt
│       └── ...
├── translations/              # 翻译文件
│   ├── 00_introduction_zh.md
│   ├── ch01_author_zh.md
│   └── ...
├── images/                    # 图片资源
├── glossary.md               # 术语表
└── output/                    # 输出文件
    ├── final.md
    ├── final.pdf
    └── final.epub
```

### 1.2 文件命名规范

- 章节翻译：`ch{XX}_{author}_{lang}.md`
- 部分翻译：`{XX}_part_{name}_{lang}.md`
- 最终版本：`{书名}_完整{语言}版_{版本}.md`

---

## 二、翻译流程

### 2.1 预处理阶段

#### 步骤1：PDF文本提取

**问题**：直接从PDF提取的文本格式混乱，包含页眉页脚、页码等干扰信息。

**解决方案**：
```python
import fitz  # PyMuPDF

def extract_pdf_text(pdf_path, output_path):
    doc = fitz.open(pdf_path)
    full_text = []
    
    for page_num, page in enumerate(doc):
        text = page.get_text()
        # 清理页眉页脚
        text = clean_header_footer(text, page_num)
        full_text.append(text)
    
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write('\n\n'.join(full_text))
```

#### 步骤2：章节分割

将完整文本按章节分割，便于并行翻译：

```python
def split_by_chapters(full_text):
    # 识别章节标题模式
    chapter_patterns = [
        r'Chapter \d+:',
        r'CHAPTER \d+',
        r'第.+章',
        r'PART \w+:'
    ]
    # 按模式分割并保存到独立文件
```

### 2.2 翻译阶段

#### 步骤3：分批翻译策略

**问题**：长文本一次性翻译质量差，容易遗漏内容。

**解决方案**：
- 按自然段落分割
- 每批不超过2000字
- 保持上下文连贯性
- 使用专业术语表

#### 步骤4：并行翻译

对于大型著作，使用多个agent并行翻译：

```python
def parallel_translate(chapters):
    tasks = []
    for chapter in chapters:
        task = translate_chapter_async(chapter)
        tasks.append(task)
    
    results = await gather_results(tasks)
    return merge_results(results)
```

### 2.3 后处理阶段

#### 步骤5：格式修复

1. 清理行前缀标签
2. 修复引号格式
3. 统一标题格式
4. 添加英文注释

#### 步骤6：质量检查

1. 章节完整性检查
2. 格式一致性检查
3. 术语一致性检查
4. 引号配对检查

---

## 三、常见问题与解决方案

### 3.1 引号格式问题 ⭐⭐⭐⭐⭐

**问题严重度**：最高

**问题描述**：
1. 引号类型混乱（英文引号、中文引号、直角引号混用）
2. 引号配对错误（左引号配左引号，右引号配右引号）
3. 引号反转（右引号在左引号之前）
4. 出现临时占位符（如 `<<QUOTE>>`）

**原因分析**：
- 多次格式转换导致引号丢失或混乱
- 简单的字符串替换未考虑配对关系
- 编码问题导致引号字符变化

**完整解决方案**：

```python
import re

def fix_quotes_completely(content):
    """
    完整修复引号格式
    确保所有引号正确配对为「」
    """
    # 步骤1：处理临时占位符
    if '<<QUOTE>>' in content:
        # 将占位符配对替换
        pattern = r'<<QUOTE>>(.*?)<<QUOTE>>'
        matches = list(re.finditer(pattern, content, re.DOTALL))
        for m in reversed(matches):
            inner = m.group(1)
            content = content[:m.start()] + f"「{inner}」" + content[m.end():]
    
    # 步骤2：将所有类型的引号转为统一标记
    # 处理各种引号类型
    quote_chars = ['"', '"', '"', ''', ''', '「', '」']
    for char in quote_chars:
        content = content.replace(char, '<<Q>>')
    
    # 步骤3：按顺序配对
    result = []
    quote_count = 0
    i = 0
    while i < len(content):
        if content[i:i+5] == '<<Q>>':
            if quote_count % 2 == 0:
                result.append('「')  # 左引号
            else:
                result.append('」')  # 右引号
            quote_count += 1
            i += 5
        else:
            result.append(content[i])
            i += 1
    
    return ''.join(result)

def verify_quotes(content):
    """验证引号配对"""
    left = content.count('「')
    right = content.count('」')
    
    # 检查反转模式
    reversed_pairs = len(re.findall(r'」[^「」]*「', content))
    
    # 检查错误配对
    left_left = len(re.findall(r'「[^「」]*「', content))
    right_right = len(re.findall(r'」[^「」]*」', content))
    
    return {
        'left_count': left,
        'right_count': right,
        'balanced': left == right,
        'reversed_pairs': reversed_pairs,
        'left_left_pairs': left_left,
        'right_right_pairs': right_right,
        'is_valid': (left == right and reversed_pairs == 0 and 
                    left_left == 0 and right_right == 0)
    }
```

**验证命令**：
```bash
python3 -c "
import re
with open('your_file.md', 'r') as f:
    c = f.read()
left = c.count('「')
right = c.count('」')
print(f'左引号: {left}, 右引号: {right}, 平衡: {left == right}')
"
```

### 3.2 行前缀标签问题 ⭐⭐⭐⭐

**问题描述**：
翻译文件中出现奇怪的行前缀标签，如：
```
#WS|# 第一章 制度化过程的经济
#KM|
#ZT|**Chapter 1: Karl Polanyi**
```

**原因**：可能是某种编码或处理过程中产生的随机标签。

**解决方案**：
```python
import re

def clean_line_prefixes(content):
    """清理所有类型的行前缀标签"""
    # 匹配 #XX| 或 #XXX| 或 #XXXX| 格式的行前缀
    patterns = [
        r'^#[A-Z]{2}\|\s*',    # #XX|
        r'^#[A-Z]{3}\|\s*',    # #XXX|
        r'^#[A-Z]{4}\|\s*',    # #XXXX|
        r'^#[A-Z]+\|\s*',      # 任意长度
    ]
    
    for pattern in patterns:
        content = re.sub(pattern, '', content, flags=re.MULTILINE)
    
    return content
```

### 3.3 表格格式问题 ⭐⭐⭐⭐

**问题描述**：
原PDF中的表格是文本型表格，直接提取后格式混乱。

**解决方案**：

1. **识别表格结构**：
```python
def identify_tables(text):
    """识别文本中的表格"""
    # 查找Table标题
    table_pattern = r'Table \d+\.\d+[:：]?\s*.+'
    tables = []
    for match in re.finditer(table_pattern, text):
        # 提取表格内容
        table_content = extract_table_content(text, match.start())
        tables.append(table_content)
    return tables
```

2. **转换为Markdown表格**：
```markdown
| 列1 | 列2 | 列3 |
|-----|-----|-----|
| 内容 | 内容 | 内容 |
```

3. **复杂表格处理**：
   - 对于跨行跨列的表格，简化处理
   - 保持数据完整性
   - 添加表格标题

### 3.4 书名和论文标题处理 ⭐⭐⭐⭐

**问题描述**：
正文中大量引用书名和论文，需要添加英文原文。

**解决方案**：

```python
# 书名对照表
TITLE_TRANSLATIONS = {
    # 经典著作
    "《经济与社会》": "(Economy and Society)",
    "《新教伦理与资本主义精神》": "(The Protestant Ethic and the Spirit of Capitalism)",
    "《国富论》": "(The Wealth of Nations)",
    "《资本论》": "(Das Kapital)",
    
    # 期刊
    "《美国社会学评论》": "(American Sociological Review)",
    "《美国社会学杂志》": "(American Journal of Sociology)",
}

def add_english_titles(content, title_dict):
    """为书名添加英文注释"""
    for cn, en in title_dict.items():
        # 只替换没有英文注释的书名
        pattern = re.escape(cn) + r'(?!\s*\([^)]*[A-Za-z])'
        replacement = f"{cn}{en}"
        content = re.sub(pattern, replacement, content)
    return content
```

**注意**：
- 只在首次出现时添加，避免重复
- 保持格式一致：`《中文书名》(English Title)`
- 学术论文标题也要处理

### 3.5 专业术语翻译 ⭐⭐⭐⭐

**问题描述**：
专业术语需要保持一致性，且首次出现时应附英文原文。

**解决方案**：

1. **建立术语表**：
```markdown
| 中文术语 | 英文原文 | 定义 |
|---------|---------|------|
| 嵌入性 | embeddedness | 经济行动嵌入在社会网络中的概念 |
| 社会资本 | social capital | 个人或群体通过社会关系获得的资源 |
| 惯习 | habitus | 布迪厄提出的概念，指持久的、可转移的行为倾向 |
```

2. **首次出现添加英文**：
```python
TERMS = {
    "嵌入性": " (embeddedness)",
    "社会资本": " (social capital)",
    "惯习": " (habitus)",
}

def add_term_english(content, terms):
    """为专业术语添加英文（仅首次出现）"""
    for cn, en in terms.items():
        if cn in content:
            # 检查是否已有英文注释
            pattern = re.escape(cn) + r'(?!\s*\([^)]*[a-zA-Z])'
            content = re.sub(pattern, f"{cn}{en}", content, count=1)
    return content
```

### 3.6 章节不完整问题 ⭐⭐⭐⭐⭐

**问题描述**：
翻译后的章节行数明显偏少，内容不完整。

**检测方法**：
```python
def check_chapter_completeness(chapter_files):
    """检查章节完整性"""
    issues = []
    for file_path in chapter_files:
        with open(file_path, 'r') as f:
            lines = len(f.readlines())
        
        # 根据章节类型判断最小行数
        min_lines = get_expected_lines(file_path)
        if lines < min_lines:
            issues.append({
                'file': file_path,
                'lines': lines,
                'expected': min_lines,
                'status': 'incomplete'
            })
    return issues
```

**解决方案**：
1. 对比源文件长度
2. 检查章节末尾是否完整
3. 必要时重新翻译

---

## 四、格式规范

### 4.1 Markdown格式标准

#### 标题层级

```markdown
# 书名（一级标题）

## 部分标题（二级标题）

### 章节标题（三级标题）

#### 节标题（四级标题）
```

#### 引用格式

```markdown
> 引用内容
> 
> 多行引用
```

#### 强调格式

```markdown
**粗体** - 用于强调重要内容
*斜体* - 用于术语或外文
```

### 4.2 标题格式规范

**章节标题格式**：
```markdown
# 第X章 中文标题

**Chapter X: English Title**

**作者名（Author Name）**

---
```

**示例**：
```markdown
# 第一章 制度化过程的经济

**Chapter 1: Karl Polanyi - The Economy as Instituted Process**

**卡尔·波兰尼（Karl Polanyi）**

---
```

### 4.3 表格格式规范

```markdown
**表X.X 表格标题**

| 列1 | 列2 | 列3 |
|-----|-----|-----|
| 内容 | 内容 | 内容 |

*注：表格说明*
```

### 4.4 图片格式规范

```markdown
![图片说明](images/figX.X.png)

*图X.X 图片标题*
```

---

## 五、专业术语处理

### 5.1 术语表结构

```markdown
# 术语表

## A

### Embeddedness（嵌入性）
经济行动嵌入在社会网络和关系中的概念。

## B

### Bounded Solidarity（有边团结）
...
```

### 5.2 人名处理规范

**格式**：`中文名（English Name）`

**示例**：
- 马克斯·韦伯（Max Weber）
- 卡尔·波兰尼（Karl Polanyi）
- 皮埃尔·布迪厄（Pierre Bourdieu）

### 5.3 书名处理规范

**格式**：`《中文书名》(English Title)`

**示例**：
- 《经济与社会》(Economy and Society)
- 《新教伦理与资本主义精神》(The Protestant Ethic and the Spirit of Capitalism)

---

## 六、质量检查清单

### 6.1 翻译完整性检查

- [ ] 所有章节都已翻译
- [ ] 章节行数合理
- [ ] 无明显内容遗漏
- [ ] 图表都已处理

### 6.2 格式检查

- [ ] 引号正确配对（「」）
- [ ] 无行前缀标签
- [ ] 标题层级正确
- [ ] 表格格式正确
- [ ] 列表格式正确

### 6.3 内容检查

- [ ] 专业术语首次出现有英文
- [ ] 人名有英文原名
- [ ] 书名有英文原名
- [ ] 术语使用一致

### 6.4 输出检查

**PDF检查**：
- [ ] 页码显示正常
- [ ] 目录生成正确
- [ ] 中文字体正常
- [ ] 表格渲染正确

**EPUB检查**：
- [ ] 目录导航正常
- [ ] 章节分割合理
- [ ] 格式显示正常

---

## 七、自动化工具

### 7.1 PDF生成脚本

```python
from weasyprint import HTML, CSS
import subprocess

def generate_pdf(md_file, output_pdf):
    """从Markdown生成PDF"""
    # 1. Markdown转HTML
    html_file = "temp.html"
    subprocess.run(["pandoc", md_file, "-o", html_file, "-s", "--toc"])
    
    # 2. CSS样式
    css = CSS(string='''
        @page { 
            size: A4; 
            margin: 2.5cm; 
            @bottom-center { 
                content: counter(page); 
                font-size: 10pt; 
            } 
        }
        body { 
            font-family: 'Noto Serif CJK SC', serif; 
            font-size: 11pt; 
            line-height: 1.6;
        }
        h1 { font-size: 20pt; page-break-before: always; }
        h1:first-of-type { page-break-before: avoid; }
        h2 { font-size: 16pt; }
        h3 { font-size: 13pt; }
        table { border-collapse: collapse; width: 100%; }
        th, td { border: 1pt solid #ccc; padding: 6pt; }
    ''')
    
    # 3. 生成PDF
    HTML(filename=html_file).write_pdf(output_pdf, stylesheets=[css])
```

### 7.2 EPUB生成脚本

```python
def generate_epub(md_file, output_epub):
    """从Markdown生成EPUB"""
    subprocess.run([
        "pandoc", md_file,
        "-o", output_epub,
        "--toc",
        "--toc-depth=2",
        "--epub-chapter-level=2"
    ])
```

### 7.3 格式修复脚本

```python
def fix_all_formats(content):
    """一键修复所有格式问题"""
    # 1. 清理行前缀
    content = clean_line_prefixes(content)
    
    # 2. 修复引号
    content = fix_quotes_completely(content)
    
    # 3. 统一标题格式
    content = unify_titles(content)
    
    # 4. 添加英文注释
    content = add_english_terms(content)
    content = add_english_titles(content)
    
    return content
```

### 7.4 最终构建脚本

```python
def build_final_output():
    """构建最终输出文件"""
    # 1. 整合所有章节
    content = merge_chapters()
    
    # 2. 格式修复
    content = fix_all_formats(content)
    
    # 3. 保存Markdown
    save_markdown(content, "output/final.md")
    
    # 4. 生成PDF
    generate_pdf("output/final.md", "output/final.pdf")
    
    # 5. 生成EPUB
    generate_epub("output/final.md", "output/final.epub")
    
    # 6. 验证
    verify_output()
```

---

## 八、待改进事项

### 8.1 已知问题

| 优先级 | 问题 | 状态 | 备注 |
|-------|------|------|------|
| 高 | 表格自动识别 | 待开发 | 目前需手动处理 |
| 高 | 图片质量优化 | 待改进 | 部分图片提取后模糊 |
| 中 | 术语一致性检查 | 待开发 | 需自动检测工具 |
| 中 | 索引生成 | 待开发 | 原书索引未翻译 |
| 低 | 参考文献格式化 | 待改进 | 格式未统一 |

### 8.2 功能增强计划

1. **翻译记忆库**
   - 建立术语和句子的翻译记忆
   - 提高全书一致性
   - 减少重复劳动

2. **智能章节分割**
   - 自动识别章节边界
   - 处理特殊格式（如附录、索引）

3. **并行翻译优化**
   - 改进多agent协调机制
   - 添加进度跟踪
   - 错误恢复机制

4. **版本控制**
   - 为每次翻译建立版本记录
   - 支持差异对比
   - 回滚功能

5. **质量评分系统**
   - 自动化翻译质量评估
   - 术语一致性评分
   - 格式完整性评分

### 8.3 工具改进

1. **PDF解析器增强**
   - 更智能的结构识别
   - 表格自动提取
   - 图片质量优化

2. **术语管理系统**
   - Web界面管理术语表
   - 批量导入导出
   - 版本历史

3. **协作平台**
   - 多人协作翻译
   - 实时同步
   - 审核流程

---

## 九、资源清单

### 9.1 必备软件工具

| 工具 | 用途 | 安装命令 |
|------|------|---------|
| Python 3.8+ | 脚本运行 | `apt install python3` |
| PyMuPDF | PDF处理 | `pip install pymupdf` |
| Pandoc | 格式转换 | `apt install pandoc` |
| WeasyPrint | PDF生成 | `pip install weasyprint` |
| pdftotext | PDF文本提取 | `apt install poppler-utils` |

### 9.2 可选工具

| 工具 | 用途 |
|------|------|
| Calibre | EPUB编辑查看 |
| xelatex | LaTeX PDF生成 |
| OCR工具 | 图片文字识别 |

### 9.3 字体资源

**中文字体**：
- Noto Serif CJK SC（思源宋体）
- Noto Sans CJK SC（思源黑体）

**安装命令**：
```bash
apt install fonts-noto-cjk
```

### 9.4 参考资源

- [Pandoc文档](https://pandoc.org/manual.html)
- [WeasyPrint文档](https://weasyprint.readthedocs.io/)
- [PyMuPDF文档](https://pymupdf.readthedocs.io/)

---

## 附录

### A. 快速命令参考

```bash
# PDF文本提取
python3 extract_pdf.py input.pdf output.txt

# 格式修复
python3 fix_format.py input.md output.md

# 生成PDF
python3 generate_pdf.py input.md output.pdf

# 生成EPUB
pandoc input.md -o output.epub --toc

# 验证引号
python3 -c "import re; c=open('file.md').read(); print(f'左:{c.count(\"「\")} 右:{c.count(\"」\")}')"
```

### B. 常见错误速查

| 错误 | 原因 | 解决方案 |
|------|------|---------|
| 引号不配对 | 多次转换导致 | 使用fix_quotes_completely() |
| 中文乱码 | 编码问题 | 确保使用UTF-8 |
| 表格错位 | Markdown格式错误 | 检查分隔符行 |
| PDF无页码 | CSS未设置 | 添加@page规则 |
| EPUB无目录 | 未指定toc | 添加--toc参数 |

### C. 本次翻译统计

| 项目 | 数值 |
|------|------|
| 总字符数 | 547,585 |
| 总行数 | 6,902 |
| 章节数 | 25 |
| 引号对数 | 1,746 |
| 书名英文注释 | 198处 |
| PDF页数 | 575页 |
| PDF大小 | 2.71 MB |
| EPUB大小 | 2.13 MB |

---


## 十、Agent翻译指令模板

### 10.1 章节翻译指令

当使用AI agent进行章节翻译时，使用以下指令模板：

```
请翻译以下学术著作章节。要求：

1. 【完整性】翻译全部内容，不要遗漏任何段落
2. 【格式】保持Markdown格式，包括标题层级、列表、表格
3. 【术语】专业术语首次出现时附英文原文，格式：中文（English）
4. 【人名】人名格式：中文名（English Name）
5. 【书名】书名格式：《中文书名》(English Title)
6. 【引号】使用中文引号「」
7. 【图片】保留图片标记 ![描述](路径)
8. 【表格】转换为Markdown表格格式

源文本：
{源章节内容}
```

### 10.2 格式修复指令

```
请修复以下翻译文本的格式问题：

1. 清理所有行前缀标签（如 #XX| 格式）
2. 修复引号配对（统一为「」）
3. 确保标题层级正确
4. 检查表格格式

源文本：
{翻译内容}
```

### 10.3 质量检查指令

```
请检查以下翻译文本的质量：

1. 章节是否完整（对比源文件行数）
2. 引号是否正确配对
3. 专业术语是否标注英文
4. 人名和书名是否标注英文
5. 是否有未翻译的英文段落

源文本：
{翻译内容}
```

---

## 修订历史

| 版本 | 日期 | 修改内容 |
|------|------|---------|
| 1.0 | 2026-02-27 | 初始版本，基于《经济生活的社会学》翻译经验 |
| 1.1 | 2026-02-27 | 添加Agent翻译指令模板，完善行前缀清理代码 |

---

*本文档将随着翻译项目的进行持续更新*

*维护者: Sisyphus Translation System*
