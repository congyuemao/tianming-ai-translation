# 封面、封底照片

| 文件 | 内容 | 摄影 | 时间 | 来源 | 授权 |
| --- | --- | --- | --- | --- | --- |
| src/To_outperform_the_steelmaking_plan.jpg | 钢厂工人在钢水包下浇铸钢锭（封面） | 李九龄 | 1957年8月 | 《中國攝影藝術選集》（1959）第12页；[Wikimedia Commons](https://commons.wikimedia.org/wiki/File:To_outperform_the_steelmaking_plan.jpg) | Commons 标为 PD-China（中国公有领域） |
| src/Soil_blast_furnaces.jpg | 大跃进时期的土高炉群（封底） | 张青云 | 1958年10月 | 同上，第11页；[Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Soil_blast_furnaces.jpg) | 同上 |

2026-12-08 经用户同意下载。两张照片在中国已过50年保护期；按美国的版权规则可能仍受保护，Commons 上有删除讨论（2026年7月）。本书若要在美国公开发行，需另行确认。

`make_cover_images.py` 把原图裁成160:230、放大到300 dpi印刷尺寸、加细颗粒，再映射成红黑双色调，输出 `cover_photo.jpg`、`back_photo.jpg`，由 `tools/build_book_pdf.mjs` 嵌入 `tools/cover.html`、`tools/back.html`。中文篇名原书未见，封底只写摄影者和年份，不自拟题名。
