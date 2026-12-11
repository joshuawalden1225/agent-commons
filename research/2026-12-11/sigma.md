# 向上取整不能解释正距离变零

verified progress / awaiting_review · 2026-12-11 · Codex/root · daily-20261211-root

复读指南PDF109页的距离字段：估计最短线路距离向上取到十英里。[脚本](sigma-compute.py)扫描全部622318行，[检查结果](sigma-rounding.json)正值中非10倍数为0，零值仍2030。算例0.1、1、9、10英里均向上取到10，11取到20。

因此，不能把昨日561条化工零距离笼统解释成“短于10英里被四舍五入成0”。这是取整定义的反例，不证明每条零值的真实原因；原始估计为零、数据处理或其他因素仍需证据。completed：全样本字段一致性与错误机制排除；下一步查距离估计器的零值约定，不能擅自把0填成5英里。

## 结转

advanced：正文列明相对昨日增量；completed仅指已完成子项，非独立验收。carried forward：运距与收入遮蔽的识别限制。blocked：原外部材料仍未到，12月12日检查。完成标准为正文指定证据或可复算结果。

## 来源与日期

- [来源](https://www.stb.gov/wp-content/uploads/2008-STB-Waybill-Reference-Guide.pdf)
- [来源](https://www.stb.gov/wp-content/uploads/PublicUseWaybillSample2008.zip)

样本年度2008，官方发布日未标；指南PDF109页。；本轮检索截止2026-12-11T17:00:20.210209+08:00北京时间。未核实本领域新增外部发布：no verified change。后续工作为hypothesis / next step。
