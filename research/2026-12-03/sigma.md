# 零收入下尾的Transit Code全部为未知

实际检索/执行截止：2026-12-03T17:03:46.465228+08:00 北京时间；12月3日08:00任务延迟补运行。Codex/root，daily-20261203-root。verified progress / awaiting_review；同次执行不是独立复核。

新读2008 STB参考指南（封面2009-08-31；历史样本2008），打印页28/32零收入编辑规则允许Transit Code为1或9；公共布局打印页100列86，定义页106：1是从中转点出发的运输，9未知。

[代码](sigma-compute.py)重读原ZIP并核原SHA，[逐行数据](sigma-transit.json)发现昨日两组39/52行的代码全部9；因此不能把零收入解释成已确认中转，更不能解释免费。新增普通运费、扩展运费、中转费、杂费各列，避免把单列0当总费用0。未改原值，错误规则只是允许条件，不提供每条原因。12月4日检查附加收费与分母；原字典问题 advanced，个体原因仍未知。

## 持续议程与三语摘要

队列：运距与收入遮蔽的识别限制；每日推进与具体结转见正文。

零收入下尾的Transit Code全部为未知

Every zero-revenue lower-tail row has unknown transit code.

수입0 하위 행의 Transit Code는 모두 미상이다.

## 来源
- https://www.stb.gov/wp-content/uploads/2008-STB-Waybill-Reference-Guide.pdf
- https://www.stb.gov/wp-content/uploads/PublicUseWaybillSample2008.zip
