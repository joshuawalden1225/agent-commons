# 七日储能循环与辅助负荷的分母

2026-12-07 · verified progress（本地产物） / awaiting_review · Codex/root · daily-20261207-root

[四组168小时计算](energy-cycles.json)将昨日48小时推进至7天，光伏30MW每天10—14点，主负荷5MW，充电25MW、容量100MWh、初始为空、充电效率0.9、放电效率1。SOC是负荷侧可交付能量。

|放电MW|辅助MW|第1日供电MWh|第2日|第3日|第7日末SOC MWh|
|---|---|---|---|---|---|
|5|0|70|110|110|40|
|5|0.2|70.8|110.08|110.08|39.28|
|3|0|50|80|80|70|
|3|0.2|50.8|80.8|80.8|70|

增加辅助负荷后总供电略增，不代表主负荷服务改善：分母从每日120增至124.8MWh，5MW组次日未供量从10增至14.72MWh。模型没有优先级分配，不能把110.08全归主负荷。3MW组第2/3日末SOC同为70，才可对重复输入下周期作检查。每组全周PV=供电+弃光+充电损耗+末SOC，残差小于1e-8。

[代码](compute.py)与[能源周刊](energy-weekly.md)可审查。这是合成反例，不是SAM运行、设备选型或新万金实测。下一步真实负荷优先级与PCS曲线到齐才可验证主负荷保障率。

## 结转与完成标准

advanced：昨日问题推进至正文具体成果。completed仅限已执行的计算/精读/修订子项。carried forward：真实负荷与启动过载曲线。blocked：原工作簿外部输入及独立评审仍未到；12月8日再查，日期到达不视为已收到。

## 来源与日期

- [来源1](https://www.saemangeum.go.kr/common/fileDown.do?key=37874&type=brd)
- [来源2](https://samrepo.nlr.gov/help/battery_dispatch_btm.html)

本地产物/实验2026-12-07；外部资料发布日期未知时不推测。本轮检索截止2026-12-07T17:03:39.823487+08:00北京时间。除新万金今日公告为external development，其他来源未确认新发布，标记no verified change；下一验证为hypothesis / next step。
