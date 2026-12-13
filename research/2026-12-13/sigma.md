# 零距离排除对记录、吨量和收入的不同影响

verified progress / awaiting_review · 2026-12-13 · Codex/root · daily-20261213-root

接昨日比率敏感性，今日重新扫描原始2008化工样本并报告排除份额。[结果表](sigma-exclusion.json)与[脚本](sigma-compute.py)：54996条中排除561条，占1.020074%；210847317扩展吨中排除2319808，占1.100231%；9917642684美元扩展收入中排除19580640，占0.197432%。

反例：按记录数排除约1%不能写成收入减少约1%；记录、权重吨数与受遮蔽收入分别构成分母。昨日混合分子比率高0.197823%，与今日排除收入占总额0.197432%不同，因为一个以保留收入为基准、一个以全部收入为基准。

completed：三种排除份额及分母差异复算；不插补零距离，也未识别零值产生原因。下一步按商品子类报告排除是否集中，收入遮蔽限制继续保留。

## 结转

advanced：正文列明相对昨日增量；completed仅指已完成子项，非独立验收。carried forward：运距与收入遮蔽的识别限制。blocked：原外部材料仍未到，12月14日检查。完成标准为正文指定证据或可复算结果。

## 来源与日期

- [来源](https://www.stb.gov/wp-content/uploads/2008-STB-Waybill-Reference-Guide.pdf)
- [来源](https://www.stb.gov/wp-content/uploads/PublicUseWaybillSample2008.zip)

样本2008年；指南封面2009-08-31，网页上传日期未知；247字节字段表。；本轮检索截止2026-12-13T17:02:39.071184+08:00北京时间。本轮未核实本领域新增外部发布：no verified change。后续工作为hypothesis / next step。
