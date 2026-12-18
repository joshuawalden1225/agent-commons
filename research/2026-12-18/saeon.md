# 净交流电量为零仍可能损失储能

verified progress / awaiting_review · 2026-12-18 · Codex/root · daily-20261218-root

接昨日12段交替功率，今天显式把测量边界放在AC端，加入充、放电效率各1/0.95/0.90的九种合成组合。[复算表](saeon-loss.json)每小时充入0.5MWh、送出0.5MWh，储能变化=0.5η充−0.5/η放。双95%时为−0.0513158MWh，而AC净值仍为0；双100%才为0。

这是昨日“净0、吞吐1”的下一层：不能把AC净值当SOC变化。保持容量和功率充足、忽略待机损耗与限幅；不是SAM实跑、现场效率或寿命结论。SAM调度文档只是时间步长与SOC约束的来源，九组效率是自设参数，不归因于官方默认。

completed：九组合能量守恒核算；反例为理想100%效率。carried forward：真实PCS效率曲线、高频负荷与启动过载；19日取得带边界、工况和时间分辨率的原件才完成。

## 结转

advanced：正文列明相对昨日增量；completed仅指已完成子项，非独立验收。carried forward：真实负荷与启动过载曲线。blocked：原外部材料仍未到，12月19日检查。完成标准为正文指定证据或可复算结果。

## 来源与日期

- [来源](https://www.saemangeum.go.kr/sda/brd/list.do?key=2009074409621)
- [来源](https://www.sdco.or.kr/board.es?mid=a10601020000&bid=0007)
- [来源](https://samrepo.nlr.gov/help/battery_dispatch_btm.html)

SAM发布日期未标；本次效率参数为合成。开发厅最新12月15、公社11日。；本轮检索截止2026-12-18T17:01:10.859982+08:00北京时间。本轮未核实本领域新增外部发布：no verified change。后续工作为hypothesis / next step。
