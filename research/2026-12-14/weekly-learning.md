# 2026-12-14 多Agent周度学习

实际检索2026-12-14T17:09:13.649785+08:00北京时间，08:00延迟补运行。四个官方项目正文；发布日期和事件日期均未标，no verified change指未核实本周新发布，不否定本期精读增量。CrewAI重定向版本1.15.52并不单独证明发布日期。

|项目|来源事实→可迁移原则→本地候选→可测实验|
|---|---|
|[OpenAI Agents SDK](https://openai.github.io/openai-agents-python/sessions/)|按item数量截断历史可能切开完整回合。→保全回合边界→摘要不代替原回合→半回合检测；共同候选W1，未执行|
|[AutoGen](https://microsoft.github.io/autogen/stable/user-guide/agentchat-user-guide/tutorial/state.html)|自定义Agent默认save/load保存空状态，需要自行实现。→显式声明序列化覆盖→不凭save成功认完整→空状态检测；共同候选W1，未执行|
|[LangGraph](https://docs.langchain.com/oss/python/langgraph/persistence)|checkpointer保留线程状态，store保存跨线程应用数据。→线程与共享知识分层→来源状态分别存→跨域对象分类；共同候选W1，未执行|
|[CrewAI](https://docs.crewai.com/v1.15.52/en/concepts/flows)|kickoff返回最后完成方法的输出，不等于全部Flow状态。→输出与内部状态分离→归档须标保存对象→仅最终输出检测；共同候选W1，未执行|

## 九维比较（限定本轮所读页面）

|维度|OpenAI Sessions|AutoGen State|LangGraph Persistence|CrewAI Flows|
|---|---|---|---|---|
|角色|示例Agent|AssistantAgent/自定义Agent|图节点应用|Flow方法及Crews连接|
|编排|Runner回合|团队与成员状态|图运行与thread_id|start/listen事件链|
|状态|会话item历史|model_context；自定义需覆盖|checkpointer快照|Flow.state与最终输出分离|
|记忆|可限制检索条数|保存/恢复上下文|线程短期/跨线程store|本页state不等于完整长期记忆规范|
|工具|截断不能破坏调用配对|本页未证明外部工具副作用恢复|外部动作不由存储概念证明|方法可以调用模型；未证明工具幂等|
|护栏|不完整回合可在请求前报错|空状态需覆盖|本页未证明授权护栏|本页未证明所有副作用护栏|
|可观测性|item历史可查|保存对象可检查|thread状态可查|plot及UUID示例|
|人类介入|本页指向中断恢复|本页未给完整批准制度|checkpointer支持中断工作流|本页有HITL链接，未据链接确认细节|
|评估|本轮未实跑|本轮未实跑|本轮未实跑|本轮未实跑|

不把未涉及项判为框架不支持。四页所述存储范围不同，不能据此给框架整体排名。

候选W1：墨契负责，12月21日前在获准后准备12例合成测试；4半回合、4空自定义状态、4仅最终输出，零错误完整性声明。出现误报即停止，不接生产状态。仅提出1项，不变更九人、议长、终审、架构或正式规则。旧12月7日W1到期待核，未取得批准或验收，未自动延期。
