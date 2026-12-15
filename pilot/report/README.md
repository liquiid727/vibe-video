# 年报试跑 · 模拟订单

用 Chrome 打开 [index.html](index.html)。页面可离线运行，请保留旁边的 deck.js 和 vendor 文件夹。直接点左侧订单量输入数字后按回车，图表与全年合计会同步更新。点「导出 PPTX」可下载五页汇报。点「还原数据」可回到原始数值。

[模拟订单表](input/monthly-orders.csv)与 [半年纪要](input/2026-06-30.md)、[年度纪要](input/2026-12-14.md)是本次演示材料。为支持离线使用，网页内置了月度数据副本，导出器内置了纪要摘要。更改原始文件不会自动同步到网页。

[原始版](exports/2026-orders-before.pptx)总计 1,200 单。[调整版](exports/2026-orders-after.pptx)的第四季度由 360 改为 480 单，合计 1,320 单。第 2 页有内嵌 Excel 数据的原生柱形图。网页导出时更新汇总数字，之后在幻灯片软件内修改图表数据时，需自行同步第一页的汇总文字。本段展示本地程序的实际运行过程，未对任何商业模型进行评分。

输入季度调整前后的目标值见 [验收对照表](acceptance/expected.csv)。在该目录执行 `node check.mjs` 可使用上级工程的 playwright-core 和本机 Chrome 重录网页截图、下载前后两份报告。再执行 `python3 verify.py` 核对月表、页数、首页总数、原生柱图缓存和内嵌工作表。导出库 PptxGenJS 4.0.1 的许可见 [vendor/LICENSE](vendor/LICENSE)。
