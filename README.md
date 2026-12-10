# Tianming AI Translation Project / 《天命》AI 自动翻译项目

> Chinese translation workflow archive for Nigel Harris, *The Mandate of Heaven: Marx and Mao in Modern China*.
>
> Nigel Harris《天命：马克思与毛泽东在现代中国》中文翻译流程归档。

This repository keeps the source PDF, chapter-level Markdown drafts, Codex polishing skill, build scripts, and generated PDF/HTML outputs used in the translation project.

本仓库保存该翻译项目使用的原始 PDF、逐章 Markdown 草稿、Codex 润色校对 skill、排版脚本，以及生成后的 PDF/HTML 成品。

## Modern Edition / 现代排印版

<img src="dist/cover.png" width="280" alt="《天命》新版封面：深墨蓝底色、暖白书名与朱砂红几何球体">

[下载 PDF](dist/天命_马克思与毛泽东在现代中国.pdf) · [HTML 阅读版](dist/mandate_of_heaven_zh.html) · [构建记录](dist/build-info.json)

2026 年 12 月 8 日修订：337 页，160 × 230 mm 开本。封面重新设计，改用1957年钢厂浇铸的历史照片（红黑双色调），并新增封底（照片来源见 [tools/cover/README.md](tools/cover/README.md)）。本版经全文校订（记录见 [logs/review/2026-12-08-proofread/](logs/review/2026-12-08-proofread/README.md)），此后按第三轮文风标准改写行文（第16—19章逐段重写），并对照英文做了总核对（记录见 [logs/review/2026-12-08-source-check/](logs/review/2026-12-08-source-check/README.md)），又通读中文改了病句（[logs/review/2026-12-08-zh-read/](logs/review/2026-12-08-zh-read/README.md)），单姓称呼一律改为全名，正文里的英文人名、企业名和政党缩写改为中文。引文核查同步至[第五十轮](reference%20check/2026-12-08-round50.md)。24 个章节文件、679 条章末注释（含校注和译注）及 32 处“原文待核”标记。

The modern edition includes a photographic cover and back cover, a compact linked contents page, 27 PDF bookmarks, and linked endnotes. The HTML embeds its fonts and supports both desktop and mobile reading. Download the HTML to read it; GitHub's file page displays its source.

生成时只显示一次章节标题。二级标题的中文数字序号后统一使用顿号。HTML 内嵌字体，可离线阅读；来源材料链接指向 GitHub 归档。

## Reading Edition / 无引注阅读版

[下载阅读版 PDF](dist/天命_马克思与毛泽东在现代中国_阅读版.pdf) · [构建记录](dist/build-info-reading.json)

2026 年 12 月 10 日阅读版：266 页（含封面、封底），与完整版同一底稿，去掉全部注号、章末注释、“原文待核”标记和译者说明，正文与完整版相同。用 `READING=1 node tools/build_book_pdf.mjs` 生成。

## Full-book Polish / 全书润色

2026 年 11 月由 Claude 按 book-translation skill 接手，对照英文把全书重新润色一遍（决定记录见 [logs/decisions.md](logs/decisions.md)）：

- 面向普通中文读者去翻译腔，按中文骨架重写长从句；不改事实、立场和语气强度，不加防御性说法。
- 润色前先建[成语俗语对照表](logs/成语俗语对照表.md)（616 条）和[讽刺反话对照表](logs/讽刺反话对照表.md)（412 条），经用户认可后照表执行；借用中文说法意译讽刺的地方，注中列出直译（“译注”）。
- 改正原稿大量错译、漏译和增译（逐章记录见 [logs/polish/](logs/polish/)）；原书事实错误照原书译出，另加校注；作者着重（原书斜体）统一为加粗。
- 三道独立复核：对照原文找改偏、终审实质错译并逐条核对不在台账里的马恩列斯毛等引文、中文通读校对（记录见 [logs/review/](logs/review/)）。核不到原文的引文一律改为据英文译出，不保留凭记忆写的中文。
- `tools/polish_guard.py` 对比润色前版本，保证段落、注号和已恢复的中文原文引文不出错；仍待定的问题汇总在 [logs/polish/OPEN.md](logs/polish/OPEN.md)。
- 随后由 Claude 亲手逐章重改行文（规则见 [logs/prose_rules.md](logs/prose_rules.md)），对照 GPT 原稿、上一版润色稿和英文，拆长从句、去翻译腔和括注，保留全部改错、注释和恢复的引文。按 `tools/style_lint.py` 统计，全书超过 45 字的长句，GPT 原稿 655 句，上一版润色稿 734 句，第一轮手改后 179 句，剩下的多是引文串联和名单罗列；括注从上一版的 469 处减到 50 处，留下的主要是外文缩写。2026 年 11 月 27 日起又以《卡尔·马克思的革命思想》《列宁传》两部译本为范例，整书第二遍重写行文，改成口语化的中文议论文笔调（规则见 logs/prose_rules.md“第二轮”），长句 207 句、括注 43 处。

2026 年 10 月 15 日的前一轮校读记录见[polish/2026-10-15.md](polish/2026-10-15.md)。

## Citation Audit / 引文核查进度

2026 年 11 月 15 日为[第四十六轮](reference%20check/2026-11-15-round46.md)（政策轮，不新增检索）：用户授权将“英文转引来源已核、中文原话未见”的条目按作者所引英文忠实译出、注明出处并撤标；第45轮记作“已落实”、实为按BBC等英文记录回译的条目也归入此类。固定225条现为 134 处已恢复中文原文、49 处据英文转引或英文记录译出、42 处已检索未落实（保留“原文待核”）。2026 年 12 月 8 日为[第四十七轮](reference%20check/2026-12-08-round47.md)：据用户购得的《〈中国工人〉文选（1950—1960）》下卷，恢复第九章注32 李椿《为什么要扩大企业管理中的民主》的原句，现为 135 处已恢复、49 处据英文译出、41 处保留“原文待核”。同日为[第四十八轮](reference%20check/2026-12-08-round48.md)：在 HathiTrust 公开全文本 SCMM 534 核到第八章注6 张何畏文章的英译，五处据英文译出撤标，现为 135 处已恢复、54 处据英文译出、36 处保留“原文待核”。随后[第四十九轮](reference%20check/2026-12-08-round49.md)在 JPRS 63925 核到第十章注41 的英译并撤标，现为 135、55、35 处。[第五十轮](reference%20check/2026-12-08-round50.md)又在 HathiTrust 公开的 FBIS Daily Report 核到三条广播和电讯的英文记录并撤标，现为 135、58、32 处。前45轮记录与原刊、页图见[引文核查目录](reference%20check/README.md)和[来源目录](reference%20check/sources/README.md)。

## Workflow / 工作流

1. **PDF to Markdown / PDF 转 Markdown**
   - Start from the source PDF.
   - Extract or convert the book text into Markdown.
   - Clean obvious extraction errors before chapter work begins.
   - 以原始 PDF 为底本，将全文抽取或转换为 Markdown，并先清理明显的识别、换行和编码问题。

2. **Chapter Split / 章节拆分**
   - Split the full Markdown into one file per preface, chapter, or afterword under `each_chapter/`.
   - Use ASCII filenames for cross-platform stability, while keeping Chinese headings inside the files.
   - 将全文按序言、章节和回顾拆分到 `each_chapter/`，文件名使用 ASCII，正文内部保留中文标题。

3. **Codex Translation Polish / Codex 润色校对**
   - Use the local skill `skills/book-translation-polish/SKILL.md`.
   - Compare each Chinese draft against the English source.
   - Preserve every substantive claim, date, quotation, note, and citation.
   - Naturalize the Chinese prose so it reads as fluent academic Chinese rather than literal English-shaped Chinese.
   - 使用本地 `book-translation-polish` skill 逐章处理：对照英文原文，补足遗漏，统一注释编号，核查人名和引文，并把中文改写为更自然的学术表达。

4. **Citation, Notes, and Quote Check / 注释与引文复核**
   - Renumber notes from 1 in every standalone chapter file.
   - Translate explanatory note prose into Chinese while preserving bibliographic metadata.
   - For Mao Zedong, party documents, newspapers, and other Chinese-language originals, restore the original Chinese wording when reliably found.
   - 每章注释从 1 重新编号；说明性注释译为中文，书目元数据保留英文；能找到中文原文的毛泽东、党史文件和报刊引文，尽量恢复原文。
   - 用户于2026年10月16日明确批准：BBC英文记录与书中引文对应后，按书中措辞忠实回译并标明BBC出处，即视作落实；无需再取得中文原广播稿或录音。校注须说明回译性质，不称为中文原句恢复。
   - Reports, cumulative ledgers, and source scans are indexed in [reference check/](reference%20check/README.md) / 历轮核查报告、累计台账及来源扫描见该目录。

5. **Human Review / 人工校对**
   - Human proofreaders review difficult passages, terminology, quotation uncertainty, and stylistic consistency.
   - Items marked as needing original-source verification are revisited manually.
   - 人工校对负责复核疑难段落、术语、引文不确定处和整体风格一致性。

6. **Integration and PDF Build / 整合与 PDF 输出**
   - `tools/build_book_pdf.mjs` collects the chapter Markdown files, renders HTML, creates pagination metadata, and generates a PDF draft.
   - `tools/pdf_finalize.py` reads exact chapter destinations and finalizes PDF metadata and bookmarks while preserving links and embedded fonts.
   - Generated outputs live in `dist/`.
   - 汇总章节后，检查标题、正文、注释和待核标记；等待字体加载完毕，再反复排版至目录页码稳定。PDF 收尾保留原有链接与字体，成品位于 `dist/`。

## Repository Layout / 仓库结构

- `each_chapter/` - chapter-level Markdown translation drafts / 逐章中文 Markdown 草稿
- `reference check/` - citation-check reports, cumulative JSON ledgers, and source materials / 引文核查报告、累计JSON台账与来源材料
- `polish/` - full-book editorial review and preservation checks / 全书润色校读记录与引文、段落保护校验
- `skills/book-translation-polish/` - local Codex skill for translation polishing / 本项目使用的 Codex 翻译润色 skill
- `tools/` - build and PDF finalization scripts / 构建与 PDF 收尾脚本
- `dist/` - generated HTML, page-map data, table of contents data, and final PDF / 生成的 HTML、页码映射、目录数据和最终 PDF
- `README.md` - bilingual project notes and workflow / 中英双语项目说明

## Build / 构建

Requires Node.js 22+, Python 3, `marked`, `playwright`, `pypdf`, and Chrome/Edge or Playwright Chromium. The builder first uses project packages, then the Codex bundled runtime when available. Font subsets are included in `tools/fonts/`; no Windows font installation is needed for ordinary builds.

普通环境先安装依赖。已配置 Codex 工作区运行时的环境可直接运行构建命令。

```powershell
npm install
python -m pip install -r requirements.txt
# If Chrome/Edge is not installed:
npx playwright install chromium
```

```powershell
node tools/build_book_pdf.mjs
```

- `BROWSER_PATH`：自定义 Chrome/Chromium/Edge 可执行文件位置。
- `PYTHON`：Python 可执行文件位置；普通 Windows 环境可设为 `python`。
- `BUILD_DATE`：覆盖排印日期，格式 `YYYY-MM-DD`；默认使用悉尼日期。
- `NODE_PATH` / `CODEX_RUNTIME_DIR`：可选的依赖位置。

Cover artwork is authored in `tools/cover.html`; typography and print/screen styles are in `tools/book.css`. To regenerate the README cover preview after a design change:

```powershell
pdftoppm -f 1 -l 1 -scale-to 1600 -singlefile -png "dist/天命_马克思与毛泽东在现代中国.pdf" dist/cover
```

中间 PDF 和预览保存在被 Git 忽略的 `tmp/pdfs/`。`dist/build-info.json` 记录译稿来源提交、核查轮次及台账 SHA-256、各章 SHA-256、被过滤的重复标题、构建日期与稳定页码结果。新增字体子集之外的字符时，按 [字体说明](tools/fonts/README.md) 重新生成字体。

## Notes / 说明

This repository is a translation workflow archive. The original work remains the intellectual property of its author and rights holders.

本仓库是翻译工作流归档。原书版权归原作者及权利方所有。
