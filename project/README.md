# 主线项目（W4 起往里长）

最终形态：**企业知识库 + 工单处理 Agent**（可演示、README、Docker、FastAPI 服务化）

| 模块 | 什么时候做 | 落点 |
|---|---|---|
| 工单意图分类器 | W4（D15） | `project/classifier/` |
| 退款审批 Agent（多工具 + 中间件） | W5（D20） | `project/refund_agent/` |
| 企业制度知识库问答（RAG） | W6（D25） | `project/kb_rag/` |
| 工单状态机（LangGraph） | W7–W8（D31/D35） | `project/ticket_graph/` |
| 拼装 + FastAPI + Docker | W9–W10（D41–D45） | `project/app/` |

**规则**：W4 起，业务包代码直接写在这里，不要只留在 `dayXX`。每个模块至少带一个 `README.md` 说明输入输出怎么跑。
