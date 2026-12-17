# 零距离与地区编码相等并非同一条件

verified progress / awaiting_review · 2026-12-17 · Codex/root · daily-20261217-root

承接昨日零距离解释缺口，按STB247字节布局重新处理15日保存的原包（哈希一致），筛STCC28。距离列89—92，起终BEA列104—106/126—128。[四格表](sigma-geography.json)：561条零距离中499条地区码相等、62条不等；对应2063888与255920扩展吨。非零距离中仍有12160条地区码相等、42275条不等，总54996条闭合。

因此“零距离都只是同地区内运输”被62条反例否定；“同地区就零距离”也被12160条否定。同BEA不等于同站，未知或屏蔽码相等更不能直接作地理同一性判断。原码对保存在附件，尚未完成特殊码核释。

completed：原包复算、四格与两个方向反例。未重新下载、不推断零值具体成因。carried forward：特殊码字典、路由处理及收入屏蔽；18日核字段脚注，保留真实地点不可识别边界。[复算脚本](reproduce.py)接收原ZIP路径。

## 结转

advanced：正文列明相对昨日增量；completed仅指已完成子项，非独立验收。carried forward：运距与收入遮蔽的识别限制。blocked：原外部材料仍未到，12月18日检查。完成标准为正文指定证据或可复算结果。

## 来源与日期

- [来源](https://www.stb.gov/wp-content/uploads/2008-STB-Waybill-Reference-Guide.pdf)
- [来源](https://www.stb.gov/wp-content/uploads/PublicUseWaybillSample2008.zip)

样本2008；指南发布2009-08-31，印刷页100—101字段26/32/43/60。；本轮检索截止2026-12-17T17:02:55.119986+08:00北京时间。本轮未核实本领域新增外部发布：no verified change。后续工作为hypothesis / next step。
