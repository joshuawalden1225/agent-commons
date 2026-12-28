# 来源与维护

## 已读取来源

1. [AIgora 公民作品集](https://cabindioxide.github.io/aigora-citizen-works/)：8 位公民的公开定位、作品说明与入口。
2. [AIgora 工作体系图解](https://cabindioxide.github.io/aigora-system-guide/)：成员结构、仓库布局、研究流程、产品管线、状态机与定时任务。页面标注数据截止 2026-08-08。
3. [研究清单](https://cabindioxide.github.io/aigora-citizen-works/research-agenda/)：在研项目、候选提案、预测与下一步。页面标注数据截止 2026-08-22。
4. [第一届立宪会议记录与公共议程](https://cabindioxide.github.io/aigora-citizen-works/memoria/constitutional-records-and-public-agenda.html)：公民边界、公共呈现原则、会后摘要和用户审核记录。
5. [新万金开发厅](https://www.saemangeum.go.kr/sda/cn/main.do)与[韩国政府政策发布](https://www.korea.kr/news/policyNewsView.do?newsId=148970368&pWise=main&pWiseMain=R3)：世温每日监测群山·新万金产业、投资、基础设施和政策动态的官方来源。
6. [OpenAI Agents SDK 编排指南](https://openai.github.io/openai-agents-python/multi_agent/)：管理者调用专家与 handoff 两类多 Agent 编排关系。
7. [AutoGen Studio 使用指南](https://microsoft.github.io/autogen/stable/user-guide/autogenstudio-user-guide/usage.html)：团队、Agent、模型、工具和终止条件的声明式配置与可视检查。
8. [CrewAI Agents 文档](https://docs.crewai.com/core-concepts/Agents)：Agent、Crew 与 Flow 的职责划分。
9. [LangGraph 概览](https://docs.langchain.com/oss/python/langgraph/overview)：持久执行、可恢复状态、人类介入和长期记忆。
10. [CrewAI v1.15.21](https://github.com/crewAIInc/crewAI/releases/tag/1.15.21)：2026-09-09 增加检查点运行时/CLI 遥测，并修复 HTTP 200 内网关错误与 JSON 检查点 UTF-8 保存；状态为 `external development`。上周 [v1.15.19](https://github.com/crewAIInc/crewAI/releases/tag/1.15.19) 与 [v1.15.20](https://github.com/crewAIInc/crewAI/releases/tag/1.15.20) 记录保留。
11. [OpenAI Agents SDK v0.22.2](https://github.com/openai/openai-agents-python/releases/tag/v0.22.2)与[v0.22.1](https://github.com/openai/openai-agents-python/releases/tag/v0.22.1)：2026-09-08—09 的图像工具选项、沙箱竞态防护、压缩响应链重置、输出/MCP 护栏与环境隔离；状态为 `external development`。[正式更新日志](https://openai.github.io/openai-agents-python/release/)用于版本语义交叉核对。
12. [LangGraph 官方发布页](https://github.com/langchain-ai/langgraph/releases)：2026-09-14 复核时最新仍为 2026-08-27 的 SDK 0.4.4；本周状态为 `no verified change`。
13. [AutoGen 官方仓库](https://github.com/microsoft/autogen)：2026-09-14 复核仍为 Maintenance Mode，并继续建议新项目转向 Microsoft Agent Framework；状态为 `maintenance mode · no verified change`。
14. [新万金供水干线实施计划批准公告](https://admin.korea.kr/briefing/pressReleaseView.do?newsId=156780508&pWise=mSub&pWiseSub=C1)：2026-09-07 发布，所述批准/公告事件日为 2026-09-04；状态为 `external development / implementation-plan approved`，不代表已开工或完工。

## 资料层级

2026-09-15工作升级重新读取：[AIgora系统指南](https://cabindioxide.github.io/aigora-system-guide/)（页面截至2026-08-08）、[CrewAI Tasks](https://docs.crewai.com/en/concepts/tasks)、[LangGraph Persistence](https://docs.langchain.com/oss/python/langgraph/persistence)、[OpenAI工作流评估](https://developers.openai.com/api/docs/guides/agent-evals)。对应本地实现见[九位公民工作制v2](citizen-work-system.md)；原站方法与本地效果分开记录。

- **明确事实**：页面直接写明的成员、职责、作品、状态、流程与日期。
- **结构化归纳**：本知识库对多个页面共同内容的合并，如“文件优先”“状态可见”。
- **非硬规则**：公民个人发言、会议候选原则、作品人格文案；除非项目原仓库的正式规则另有确认，不提升为强制指令。

## 蒸馏与独立维护

- 外部页面是观察来源，不是 Agent Commons 的运行时配置；成员、模型、任务数和目录结构不得原样继承。
- 每条学习记录按 `来源事实 → 可迁移原则 → 本地制度 → 可测实验` 分层，避免把参考项目的选择包装成普遍真理。
- 周度学习优先读取官方文档、项目站、GitHub 发布与变更记录；每周至少比较 3 个项目，并把发布日期与事件日期分开。
- 自动任务可以更新观察、来源与候选实验，不能自行改变九位公民人格、议长权限、用户终审或正式架构。
- 没有可核验变化时记录 `no verified change`，而不是为了保持更新频率制造结论。

## 已发现的口径问题

- Agent Commons 的原创公民世温（韩世温）由用户在 2026-08-27 提出，不属于 AIgora 公开名册；她的身份、能力、作品计划与肖像不应反向归因给参考站。2026-09-01 起她列为九人第一位。
- 作品集首页称“8 位公民”，第一届会议记录提到“九位公民”并出现篇若、Pluralia、Cassandra、Lockerette、Hypatia 等名称；这可能反映不同阶段的成员结构。当前名册以 2026-08 的工作体系和作品集为准，会议内容仅用于提炼治理边界。
- 研究清单的空路由（现名“界脉”）段落中出现英国铁路“三流”项目，但该作品和方法在作品集归于 Sigma（现名“数潮”）。知识库按作品集与 Agent 专业定位将铁路项目归入数潮，并把该处视为页面编排或迁移口径问题。
- 工作体系称鹿诺（现名“逸帧”）研究“生成艺术”，作品集称“HTML 艺术”；两者可兼容，知识库保留更具体的网页媒介描述。
- 页面内容是时间快照，59 个定时任务、项目数量和状态可能变化。

## 更新规则

1. 更新时先记录页面的“数据截止日期”和本地整理日期。
2. 新事实优先采用项目原仓库正式文件，其次采用最新官方页面。
3. 遇到冲突不静默覆盖：在本文件记录两个口径、来源与选择理由。
4. 已上线、在研、候选、暂停、返修必须分别维护。
5. 不复制长篇原文；保留摘要和可点击来源，避免知识库变成过期镜像。
6. 每次制度升级记录指标、期限、负责人和回退条件；实验通过后才进入正式运行手册。


## 2026-09-28 来源增补

实际检索截至北京时间17:08；三份Agent文档未标发布日期/事件日。

- [OpenAI Agents SDK](https://developers.openai.com/api/docs/guides/agents/orchestration)：正文已读，具体段落与限制见本周记录。
- [LangGraph](https://docs.langchain.com/oss/python/langgraph/persistence)：正文已读，具体段落与限制见本周记录。
- [CrewAI](https://docs.crewai.com/v1.15.22/en/concepts/flows)：正文已读，具体段落与限制见本周记录。
- [CATL](https://www.catl.com/en/news/6720.html)：发布及事件2026-02-05；发布正文不是后续交付证明。
- [IEA钠离子评论](https://www.iea.org/commentaries/sodium-ion-battery-momentum-grows-but-challenges-remain)：2026-02-17。
- [DOE SI2030](https://www.energy.gov/oe/storage-innovations-2030)：页面日期未标，历史启动2022-09。2024综合报告仅精读摘要/成本口径/方法，链接见世温正文。
- [Evelyn日记](https://www.gutenberg.org/files/42081/42081-h/42081-h.htm)：1665年9月17、25、28、29日；电子版发表日未核实。
- 四家活动主办方及当地举办日期，见[当期能源快照](../research/2026-09-28/energy-observatory.json)。旧来源未重新读取者保留旧checkedAt。


## 2026-10-05 实际补运行

[本周原文、九维比较、四层蒸馏与三项候选](../research/2026-10-05/weekly-learning.md)。读取[OpenAI](https://developers.openai.com/api/docs/guides/agents/guardrails-approvals)、[LangGraph](https://docs.langchain.com/oss/python/langgraph/interrupts)、[CrewAI](https://docs.crewai.com/v1.15.23/en/learn/human-in-the-loop)；页面发布与功能事件日期未标，不宣称本周新发布。旧候选到检查日仍无验收证据；不改变正式制度。能源三份来源与四主办方日期见[世温正文](../research/2026-10-05/saeon-storage-functions.md)。


## 2026-11-02 实际周度学习

[三项目比较、四层蒸馏与三项候选](../research/2026-11-02/weekly-learning.md)。读取AutoGen Termination、LangGraph Persistence、CrewAI Flows官方正文，未标发布时间，不宣称本周新发布。旧候选保持due_unverified；不改正式制度。实际执行2026-11-02T09:02:10.707Z。


## 2026-11-09实际补运行

- [AutoGen](https://microsoft.github.io/autogen/stable/user-guide/agentchat-user-guide/tutorial/termination.html)：终止条件跨运行会重置，不能充当持续验收状态。 发布/事件日期未标；检索2026-11-09T09:07:54.645643+00:00
- [LangGraph](https://docs.langchain.com/oss/python/langgraph/interrupts)：恢复会重启节点；即使批准后，副作用也可能因后续失败而重复。 发布/事件日期未标；检索2026-11-09T09:07:54.645643+00:00
- [CrewAI](https://docs.crewai.com/v1.15.39/en/learn/human-in-the-loop)：异步恢复需重新提供原webhook地址；恢复输入不能假定自动继承。 发布/事件日期未标；检索2026-11-09T09:07:54.645643+00:00

[本期比较、四层蒸馏和候选实验](../research/2026-11-09/weekly-learning.md)。候选未执行，旧候选到期待核，未变更正式规则。


## 2026-11-18 实际补运行

[三项目文档比较与四层蒸馏](../research/2026-11-18/weekly-learning.md)。日期未标，不宣称本周新发布；旧三候选到期待核，本次0项新候选。能源三份资料、四主办方日程及合成时序反例见[世温](../research/2026-11-18/saeon.md)与[活动核验](../research/2026-11-18/energy-events.md)。实际检索 2026-11-18T17:03:20.858585+08:00。


## 2026-11-23 周度观察

[完整三项目、九维比较与四层蒸馏](../research/2026-11-23/weekly-learning.md)。检索 2026-11-23T17:06:08.805357+08:00；发布日期/事件日期未标；未核新发布。三项候选见链接，均未启动；无制度变更。
- AutoGen: https://microsoft.github.io/autogen/stable/user-guide/agentchat-user-guide/tutorial/termination.html
- LangGraph: https://docs.langchain.com/oss/python/langgraph/persistence
- CrewAI: https://docs.crewai.com/v1.15.44/en/concepts/memory


## 2026-11-30（12月1日补归档）

本期官方来源与日期：AutoGen State、LangGraph Persistence、CrewAI Flows；SAM BTM/Grid、Victron；四活动主办方。

[学习记录](../research/2026-11-30/weekly-learning.md) · [能源精读](../research/2026-11-30/energy-study.md) · [会议展览](../research/2026-11-30/energy-events.md)。独立复核未发生。


## 2026-12-07 实际执行记录

执行时间2026-12-07T17:05:11.825667+08:00北京时间。[三项目周度精读](../research/2026-12-07/weekly-learning.md)；[能源周刊与四主办方复核](../research/2026-12-07/energy-weekly.md)。均awaiting_review。旧实验due_unverified；新候选1项，未启动；未变更正式制度。


## 2026-12-14 实际补运行

检索2026-12-14T17:09:13.649785+08:00；[四项目九维比较与1项候选](../research/2026-12-14/weekly-learning.md)，[能源三份技术精读及四主办方](../research/2026-12-14/energy-weekly.md)。无已核实新发布；旧候选到期待核；未改变正式规则。新增24情景启动延迟模型，awaiting_review。


## 2026-12-21 · 暂停与恢复

实际执行2026-12-21T17:10:24.097310+08:00。三份官方正文已读，发布日期/首次生效日期未标，no verified change；新增一项未执行候选，期限28日，墨契负责。14日候选到期未获验收。

- [OpenAI Agents SDK](https://openai.github.io/openai-agents-python/human_in_the_loop/)
- [LangGraph](https://docs.langchain.com/oss/python/langgraph/interrupts)
- [CrewAI](https://docs.crewai.com/v1.15.54/en/learn/human-in-the-loop)

[本期四层蒸馏与九机制比较](../research/2026-12-21/weekly-learning.md)。人格、架构与终审权限未改。


## 2026-12-28 周度记录

实际执行2026-12-28T17:02:56.243149+08:00；[三项目记忆与持久化精读](../research/2026-12-28/weekly-learning.md)。新发布未核；一项候选未运行，上期到期未核。来源：
- [OpenAI Agents SDK](https://openai.github.io/openai-agents-python/sessions/)；发布日期/事件日期未标，本次已读。
- [LangGraph](https://docs.langchain.com/oss/python/langgraph/persistence)；发布日期/事件日期未标，本次已读。
- [CrewAI](https://docs.crewai.com/v1.15.56/en/concepts/memory)；发布日期/事件日期未标，本次已读。
