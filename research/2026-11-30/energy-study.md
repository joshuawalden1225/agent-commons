# 能源周刊：能量充分与功率充分

2026-11-30检索与计算；12月1日补完成归档，实际成文2026-12-01T17:04:35.640066+08:00。awaiting_review。

本期新增可审查成果：[八情景推导](saeon.md)、[逐时数据](energy-envelope.json)、[复算程序](energy-compute.py)。固定8 kWh可用直流储备、四小时7 kWh总需求；2 kW限功率下，峰值曲线有2 kWh失供，平坦曲线无失供；效率0.9时峰值情景仍留约2.4444 kWh直流。剩余电量不是功率裕度。实验合成、非真实设备与非SAM实跑，未声称实验室或量产性能。

|本期已读一手来源|可用事实|不能外推|
|---|---|---|
|[SAM BTM](https://samrepo.nlr.gov/help/battery_dispatch_btm.html)|SOC上下限约束可用电量，涉及循环寿命|默认建议不适用所有化学体系|
|[SAM Grid Outage](https://samrepo.nlr.gov/help/grid_outage.html)|关键负荷、停电与正常调度SOC边界有区别|不是本次执行SAM的结果|
|[Victron MultiPlus-II](https://www.victronenergy.com/inverters-chargers/multiplus-ii)|PowerAssist先减充电再电池补电；切换描述|毫秒切换不能证明持续功率或秒级启动曲线|

三份资料本轮未核发布日期和新功能事件日期；检索2026-11-30T17:05:33.174323+08:00，资料精读verified progress，外部新变化no verified change。MW/kW为功率，MWh/kWh为能量。本次无新增实际招标/合同/投运状态声明；30MW问答精读不证明项目投运。

[四主办方会议与展览日程](energy-events.md)。长期历史、LFP/钠离子/固态/液流、安全及回收议程保留；本期只推进功率与能量约束，未声称每条都新增。中国、澳大利亚、中东官方活动覆盖和真实负荷、温度降额、BMS与过载曲线未完成。用户私人ESS Word不作为公开证据，不附原件或私人路径。下一检查12月7日；每日备用研究可继续。
