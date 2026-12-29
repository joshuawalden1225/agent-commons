# 双字段零值交叉表：零值不对称，仍不能判为空载

verified progress / awaiting_review · 2026-12-29 · Codex/root · daily-20261229-root

重新下载官方2008 ZIP并验证PUB08A SHA与24日一致，复算[实际吨×计费吨交叉表](sigma-zero-cross.json)。STCC28共54996条：两字段均正45786；实际0/计费正9198；双零12；实际正/计费0为0条。前三类加总一致，双零12属于零实际9210之内。

计费正/实际0的未加权计费吨为2200273；两字段均正时计费9942493、实际9986080。expandedRecords另列，不能把未加权吨与扩展记录数相除形成伪平均吨位。

新判断是零值分布具有字段方向性，不是“两个字段同样缺失”。反例：若把所有实际0当空载，会忽略9198条仍有正计费吨；但这些正值也不能证明实际装载状态，公开转换规则和缺失编码仍未知。数据重获成功不解除领域签字阻塞。

## 结转与边界

advanced为正文所述增量；completed只指列明子项，非独立验收。carried forward：运距与收入遮蔽的识别限制。blocked：原外部输入与独立复核未到；12月30日检查。完成标准是取得正文指定证据或重现结果，日期到达不等于完成。

## 来源与日期

- [原始来源](https://www.stb.gov/wp-content/uploads/2008-STB-Waybill-Reference-Guide.pdf)
- [原始来源](https://www.stb.gov/wp-content/uploads/PublicUseWaybillSample2008.zip)

实际研究2026-12-29；历史材料及事件日期见正文和来源总表。 本次检索/精读截止2026-12-29T17:01:56.860581+08:00北京时间。外部新增11932及1955公告为external development，其他外部新增未核实；历史精读或本地产物为verified progress。后续为hypothesis / next step。
