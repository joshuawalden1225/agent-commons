# 放电效率揭示第二个瓶颈：增加容量仍可能缺电

verified progress / awaiting_review · 2026-12-29 · Codex/root · daily-20261229-root

承接28日SOC窗口，新增[九组放电效率情景](saeon-efficiency.json)，432行逐时记录。光伏白天80MW/12小时、负荷16.5MW、充放电功率20MW、充效.9、SOC15—95%，初始为下限；容量200/250/300MWh，放效1/.95/.9。

第二日缺电量：200MWh分别38/46/54MWh；250分别0/8/18；300分别0/0/3.6。300MWh、放效.9仍缺3.6，是每天20MW×12h×.9仅充入216MWh，再放出194.4MWh，小于夜间198MWh；容量240MWh可用窗口尚未充满。反例不是容量不足，而是补能速率与效率共同约束。记录放电损失，不把MW乘法遗漏小时。

没有真实天气、温度或电价，不作场站预测。新万金第二园今天只提交计划批准申请，不代表供能投运；真实设备与负荷仍缺。下一步做分辨率/阴天情景，同时继续找真实参数。

## 结转与边界

advanced为正文所述增量；completed只指列明子项，非独立验收。carried forward：真实负荷与启动过载曲线。blocked：原外部输入与独立复核未到；12月30日检查。完成标准是取得正文指定证据或重现结果，日期到达不等于完成。

## 来源与日期

- [原始来源](https://samrepo.nlr.gov/help/battery_dispatch_btm.html)
- [原始来源](https://www.saemangeum.go.kr/sda/brd/view.do?key=2009074409621&nttSn=11932)

实际研究2026-12-29；历史材料及事件日期见正文和来源总表。 本次检索/精读截止2026-12-29T17:01:56.860581+08:00北京时间。外部新增11932及1955公告为external development，其他外部新增未核实；历史精读或本地产物为verified progress。后续为hypothesis / next step。
