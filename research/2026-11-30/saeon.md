# 总电量够用仍可能失供：功率约束八情景

实际执行/检索截止2026-11-30T17:05:33.174323+08:00（北京时间），08:00补运行；Codex/root；daily-20261130-root。verified progress / awaiting_review；非独立复核。

新增[八情景与逐时轨迹](energy-envelope.json)。初始可用直流8 kWh，一小时步长、无补能；平坦负荷1.75 kW×4与峰值负荷[1,1,4,1] kW均需7 kWh，PCS输出上限2/4 kW、放电效率.9/1。计算served=min(load,PCS,remaining×efficiency)，remaining减served/efficiency。效率.9且PCS2时，平坦负荷失供0、剩余直流约.2222 kWh；峰值失供2 kWh、剩余约2.4444 kWh。PCS4时两者失供0。不是把剩余储能误称可随时满足功率。

反例推进：上周SOH/SOC讨论能量储备，今日固定储备只改变负荷峰值及功率限制，说明能量充分并非充分条件。三份已读资料：SAM调度页SOC约束；Grid Outage页关键负荷与停电SOC；Victron产品页PowerAssist及切换描述。三者均未标本轮可核发布/事件日期，不称新功能。毫秒级切换不能直接证明持续输出容量；本合成模型不是SAM软件运行，也不指定实际型号额定功率。真实温度、BMS、秒级启动、辅助损耗仍缺。

新万金问答第10页把年度保证供电量解释为发电方向供电方按合同保证的再生能源最低供给量；购买意向资料要求与供电方相关，任意补交用电方意向时其信息不属所述扣分对象。意向书不等于成交合同。第11—12页解释此前再公募期间，不套用为当前30日结果。电价条款仍未读到。详见每日专项与[活动记录](energy-events.md)。

## 结转与完成标准
advanced功率/能量反例；12月1日查实际PCS与辅助损耗，电价后续页carried forward。完整设备曲线及负荷原件才能实证验收。
研究队列：真实负荷与启动过载曲线。外部输入未到不解除blocked。

## 三语摘要
总电量够用仍可能失供：功率约束八情景

Eight power-limit scenarios: adequate energy can still leave load unmet.

출력 제약8시나리오: 에너지가 충분해도 미공급이 생긴다.

## 来源
- https://samrepo.nlr.gov/help/battery_dispatch_btm.html
- https://samrepo.nlr.gov/help/grid_outage.html
- https://www.victronenergy.com/inverters-chargers/multiplus-ii
- https://www.sdco.or.kr/boardDownload.es?bid=0007&list_no=1931&mid=a10601020000&seq=5
