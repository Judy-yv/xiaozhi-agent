# LangGraph ReAct Tool Agent (XiaoZhi)
【小智｜基于LangGraph的ReAct工具调用智能体】

> 🇬🇧
A ReAct-style AI Agent demo built on LangChain & LangGraph.
The large model can autonomously identify user intent and select proper tools to complete tasks. It supports persistent conversation memory and streaming token output.
> 🇨🇳
基于 LangChain + LangGraph 搭建的 ReAct 范式智能体项目。
大模型能够自主识别用户意图、选择对应工具完成任务，支持持久化对话记忆与流式文本输出。

## ✨ Features / 功能特性
- 🌤 Weather Query | 天气查询：模拟北京、上海、广州、深圳、杭州实时天气
- 🧮 Math Calculator | 数学计算器：安全解析并执行数学表达式
- 🌐 Text Translator | 文本翻译：支持中文与英/日/韩文互译（模拟实现）
- 🧠 Conversation Memory | 对话记忆：LangGraph MemorySaver 保存上下文
- ⚡ Streaming Output | 流式响应：逐Token实时打印模型输出
- 🛠 Modular Tools | 模块化设计：轻松新增自定义工具
- 🤖 LLM Support | 兼容 OpenAI 协议接口（本项目使用 DeepSeek）

## 🛠 Tech Stack / 技术栈
- Python >=3.10
- LangChain / LangGraph
- langchain-openai
- python-dotenv

## 📦 Installation / 部署步骤
1. Clone repository | 克隆项目
```bash
git clone https://github.com/Judy-yv/langgraph-react-tool-agent.git
cd langgraph-react-tool-agent