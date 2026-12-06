![Agent From Scratch 封面](.assets/README/cover.jpg)

## 项目简介

`agent-from-scratch` 是一套从 0 到 1 手写通用终端 Agent 的实战教程与配套代码仓库。全书围绕同一项目 `mini-agent`，基于 Python、标准 OpenAI 兼容 API 与极简依赖，按六大工程层次逐步构建完整的 `Model + Harness` 运行时。

![Agent Harness 全景架构](.assets/README/agent-architecture-overview.svg)

## 教程目录

### 第一部：最小闭环 —— 跑通你的第一个 Agent

| 章节 | 教程正文 | 配套代码 | 状态 |
| --- | --- | --- | --- |
| 第 1 章 | [01-解构 Agent 架构：从单轮问答到 Model + Harness 循环](docs/part-01-minimal-loop/01-解构%20Agent%20架构：从单轮问答到%20Model%20+%20Harness%20循环.md) | `code/ch01/` | 已完成 |
| 第 2 章 | 手写核心 Agent Loop：Tool Calling、消息状态机与终止条件 | `code/ch02/` | 待发布 |
| 第 3 章 | 打磨原生工具层：文件读写、精确编辑、代码检索与 Shell 执行 | `code/ch03/` | 待发布 |
| 第 4 章 | 流式输出与终端交互：SSE 解析、工具状态渲染与优雅中断 | `code/ch04/` | 待发布 |

### 第二部：上下文工程 —— 让 Agent 在长任务中保持清醒

- 第 5 章：系统提示词与指令装配：静态前缀、项目规范与 Prompt Caching
- 第 6 章：对抗上下文腐烂：大输出卸载、结果裁剪与分层压缩（Compaction）
- 第 7 章：会话持久化与断点续跑：Append-Only 日志、状态快照与分支回溯
- 第 8 章：跨会话长期记忆：事实提取、层级索引与按需召回

### 第三部：规划与扩展 —— 从能干活到会拆解、可插拔

- 第 9 章：结构化任务规划：Todo 列表、依赖图（DAG）与自我校验循环
- 第 10 章：Agent Skills 机制：三层渐进式披露按需加载领域能力
- 第 11 章：接入 MCP 协议：手写 MCP Client 动态挂载外部工具生态
- 第 12 章：知识检索接入：将混合检索 RAG 封装为 Agent 按需工具

### 第四部：安全与控制面 —— 给自主执行装上刹车与护栏

- 第 13 章：权限分级与人机协同（HITL）：只读放行、变更审批与白名单规则
- 第 14 章：生命周期 Hooks 系统：在关键节点注入确定性规则
- 第 15 章：执行环境沙箱化：隔离文件系统、进程与网络边界
- 第 16 章：容错、重试与预算控制：让 Agent 稳定跑完长流程

### 第五部：子智能体与多 Agent 协作 —— 突破单上下文瓶颈

- 第 17 章：Subagent 架构：隔离探索上下文与专业子任务派发
- 第 18 章：后台异步任务与事件驱动：长耗时命令托管与非阻塞执行
- 第 19 章：多 Agent 团队协作：角色分工、共享任务板与消息协议
- 第 20 章：并发写冲突隔离：基于 Git Worktree 的多分支并行执行

### 第六部：评测、可观测与工程交付 —— 走向生产可用

- 第 21 章：全链路可观测性：Trajectory 追踪、Token 账本与可视化回放
- 第 22 章：构建 Agent Eval 体系：自动化评测、回归基线与稳定性指标
- 第 23 章：架构解耦与服务化：Core Runtime、Client-Server 与多端接入
- 第 24 章：总装实战与架构复盘：端到端验收与演进清单

## 快速运行

### 1. 安装依赖

```bash
uv sync
```

### 2. 配置模型环境变量

复制 `.env.example` 为 `.env`，填入兼容 OpenAI Chat Completions 协议的接口地址、密钥和模型名称：

```bash
cp .env.example .env
```

### 3. 运行第 1 章代码

```bash
uv run python code/ch01/main.py "用三句话解释 HTTP Keep-Alive"
```

### 4. 运行离线单元测试

```bash
uv run pytest
```

## 仓库目录结构

```text
agent-from-scratch/
├── README.md
├── AGENTS.md
├── pyproject.toml
├── .env.example
├── .assets/
│   └── README/
│       ├── cover.jpg
│       └── agent-architecture-overview.svg
├── docs/
│   └── part-01-minimal-loop/
│       ├── 01-解构 Agent 架构：从单轮问答到 Model + Harness 循环.md
│       └── .assets/
├── code/
│   └── ch01/
└── tests/
    └── test_ch01.py
```
