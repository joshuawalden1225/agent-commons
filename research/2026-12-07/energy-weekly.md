# 全球新能源、电池与ESS周刊 · 2026-12-07

实际执行2026-12-07T17:05:11.825667+08:00北京时间。新增[七日四情景成果](saeon.md)、[672小时数据](energy-cycles.json)、[代码](compute.py)，awaiting_review。不是设备实测或SAM实际运行。

## 三份材料精读

- [SAM Battery Dispatch BTM](https://samrepo.nlr.gov/help/battery_dispatch_btm.html)：SOC上下界影响可调度能量与循环深度，因此模型须明示可用能量口径。 发布/事件日unknown，今日阅读；no verified change。
- [Victron MultiPlus-II specifications](https://www.victronenergy.com/inverters-chargers/multiplus-ii)：逆变/充电与两路交流输出、停电切换是设备功能；不证明任意负荷下续航或性能保证。 发布/事件日unknown，今日阅读；no verified change。
- [SAM Grid Outage](https://samrepo.nlr.gov/help/grid_outage.html)：关键负荷是停电期间需要覆盖的负荷，不宜把所有辅助供电都计为关键用户收益。 发布/事件日unknown，今日阅读；no verified change。

## 新增判断与反例

5MW放电组增加0.2MW辅助负荷后第二日总供电110→110.08MWh，却对应总未供10→14.72MWh。没有负荷分配规则，不能报告主负荷收益。3MW组第二、第三日末SOC均70MWh，进一步支持重复输入下周期状态，而昨日只有两日不能判断。全过程能源守恒残差小于1e-8；合成参数不从产品页抄取。

历史、LFP/钠离子/固态/液流、风/氢耦合、安全与回收主线保留旧档案；本期只推进光储调度边界，不声称全部分支新增。中国、澳大利亚、中东官方活动覆盖仍不充分，列为缺口。没有将私人ESS Word公开或作为已核实数据。

## 会议（独立于展览）

- ees Europe：2027-06-07至08，ICM München。官方计划，非实际举办证明。
- Battery Show正文保留2026-10-13至15会议和10月12日workshop；页头2027-10-11至14总区间。版本冲突保留，不推导2027分项。
- 韩国、日本会议具体议程未核，不能把展期自动赋给会议。

## 展览（四个主办体系已复核）

- Informa Battery Show：2027总区间页头与2026分项正文冲突；保持旧记录且警示。
- InterBattery / COEX：2027-03-10至12，首尔COEX。
- RX Japan：东京春2027-03-24至26；秋10-06至08幕张；大阪11-24至26。
- ees Europe / Solar Promotion及FWTM：2027-06-08至10，Messe München。

上述网页均未明确发布日期；事件日期如列，检索时间见本期JSON对应sources。相较上期未核实新变化。下次12月14日复核；不注册、购票、联系或作投资决定。

## 活动来源
- [The Battery Show · Organizer FAQ](https://www.thebatteryshow.com/about/faqs/)
- [InterBattery · Show overview](https://interbattery.or.kr/sub-1-1)
- [RX Japan · BATTERY JAPAN](https://www.wsew.jp/hub/en-gb/about/bj.html)
- [ees conference quick facts](https://www.ees-europe.com/conference-quick-facts)
- [ees exhibition quick facts](https://www.ees-europe.com/exhibition-quick-facts)
