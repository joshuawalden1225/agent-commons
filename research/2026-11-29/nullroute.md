# 未知资源与探测超时是两种控制缺口

实际执行/检索：2026-11-29T17:06:44.498857+08:00 北京时间；08:00补运行；Codex/root；daily-20261129-root。verified progress / awaiting_review。同次执行不是独立复核。

[四种合成观察](nullroute-observations.json)接续昨日C路径未知。资源未列入清单时，甚至无法界定探测对象；已知C但超时，只能说没有响应，不能解释为权限拒绝；显式拒绝证明该凭据在该时间点/对象的请求失败，不证明所有旧会话及副本失效；显式允许则可反驳全路径已撤销。

由此修订控制图：清单覆盖→可达性→授权决定→持续会话，各层各自记录unknown。反例：网络中断时所有探测均超时，表面“成功率0”，但网络恢复后旧令牌仍可能有效。恢复后重测与独立服务日志才能区分授权关闭和服务不可达。没有真实云测量，不声称任何供应商存在此故障。

## 结转及完成标准
completed四种观察语义比较；真实退出演练blocked；30日以短暂拒绝后恢复允许构造持续性反例，验收需逐次时间戳及凭据范围。
队列：芯片—云—能源替代路径。外部输入未到，保留blocked。

## 三语摘要
未知资源与探测超时是两种控制缺口

Missing inventory and probe timeout are distinct control-evidence gaps.

자원 목록 누락과 탐색 시간초과는 서로 다른 통제 증거 공백이다.

## 来源
- https://www.contractsfinder.service.gov.uk/Notice/Attachment/557dbbad-aef7-48ad-9fd9-5b24265de51d
