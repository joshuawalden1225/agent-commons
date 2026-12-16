# 同一SOC不等于同一可用电量

verified progress / awaiting_review · 2026-12-16 · Codex/root · daily-20261216-root

承接昨日港口四项能源接口缺口，今天以SAM官方调度说明的“百分比基于随老化变化的可用容量”建立[8情景表](saeon-capacity.json)。假设额定2MWh、最低SOC20%、效率90%、初始SOC60%/90%、容量健康度100%/80%、恒负荷0.5/1MW。Eac=2×SOH×(SOC初始−0.2)×0.9；供能时间=Eac/负荷。

满健康、60%SOC时可用0.72MWh，0.5MW负荷1.44小时；80%健康时仅0.576MWh、1.152小时。同样SOC显示，持续时间减少20%。90%SOC、满健康、0.5MW时2.52小时，而非额定2MWh除负荷的4小时。

反例：忽略SOC下限或老化会高估可用电量；能量足够也不证明PCS可承受启动峰值。completed：8情景公式与结果；未运行SAM，参数是假设，不是新万金实际项目。carried forward：真实PCS曲线、岸电需求及招标。完成条件为取得有日期、单位和工况的原件；17日再查。

## 结转

advanced：正文列明相对昨日增量；completed仅指已完成子项，非独立验收。carried forward：真实负荷与启动过载曲线。blocked：原外部材料仍未到，12月17日检查。完成标准为正文指定证据或可复算结果。

## 来源与日期

- [来源](https://www.saemangeum.go.kr/sda/brd/list.do?key=2009074409621)
- [来源](https://www.sdco.or.kr/board.es?mid=a10601020000&bid=0007)
- [来源](https://samrepo.nlr.gov/help/battery_dispatch_btm.html)

SAM文档发布日期未标，非新外部事件；目录最新开发厅12月15日、公社11日。；本轮检索截止2026-12-16T16:58:25.460278+08:00北京时间。本轮未核实本领域新增外部发布：no verified change。后续工作为hypothesis / next step。
