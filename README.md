🚀 Food Delivery AI Agent

An end-to-end Agentic AI System built using LangGraph, Ollama, FastAPI, Streamlit, SQLite, and FAISS. The project demonstrates modern AI engineering concepts including tool calling, memory, multi-agent workflows, retrieval-augmented generation (RAG), planning agents, and conversational interfaces.

📌 Overview

This project started as a simple LangGraph application and evolved into a production-style AI system.

The agent is capable of:

Understanding user requests
Using tools to retrieve information
Maintaining conversation memory
Storing checkpoints in SQLite
Answering questions using a knowledge base
Performing vector-based retrieval using FAISS
Executing multi-agent workflows
Creating plans and executing them
Serving responses through FastAPI
Providing a chat interface using Streamlit
Running locally using Ollama

🏗️ Architecture

User
 ↓

Streamlit UI
 ↓

FastAPI Backend
 ↓

LangGraph
 ↓

Supervisor
 ↓

Specialized Agents
 ↓

Tools / RAG
 ↓

FAISS Retriever
 ↓

Ollama (Qwen2.5)
 ↓

Response

🚀 Features
✅ LangGraph Workflows
State-based execution
Directed graph architecture
Conditional routing
Reusable graph patterns
✅ Tool Calling

The agent can invoke tools dynamically.

Examples:

What is the price of burger?

↓
Tool Call

↓
get_price()

↓
Response

✅ Streaming Responses

Supports token streaming for improved user experience.

User Input
 ↓
Streaming Output

✅ SQLite Persistence

Conversation state is persisted using SQLite.

Generated files:

chat.db
chat.db-wal
chat.db-shm

✅ Multi-Agent System

Supervisor-driven architecture.

Supervisor

├── Menu Agent
├── Recommendation Agent
└── Order Agent

✅ Subgraphs

Agents can contain their own internal workflows.

Main Graph
    ↓
Menu Subgraph
    ↓
ToolNode
    ↓
Response

✅ Retrieval-Augmented Generation (RAG)
The project supports:

Text Documents
PDF Documents
Multiple Documents

Pipeline:

Document
 ↓

Chunking
 ↓

Embeddings
 ↓

FAISS
 ↓

Retriever
 ↓

LLM
 ↓

Answer

✅ Vector Search

Uses FAISS for semantic search.

Benefits:

Fast Retrieval
Offline Usage
Local Deployment
No API Cost

✅ Planning Agent

Implements a planning workflow.

Goal
 ↓

Planner
 ↓

Execution Plan
 ↓

Executor
 ↓

Result

Example:

Plan a birthday party

↓

1. Determine budget
2. Create guest list
3. Arrange food
4. Schedule event

✅ Reflection Agent

The agent can review and improve its own output.

Planner
 ↓

Executor
 ↓

Reflector
 ↓

Reviser
 ↓

Final Answer

✅ FastAPI API Layer
Endpoints:
GET  /
POST /chat

✅ Streamlit Interface

Provides:
Chat Interface
Conversation History
Loading Indicators
Backend Integration

🧰 Technology Stack
Core Frameworks

LangGraph
LangChain

LLM

Ollama
Qwen2.5:3B

Vector Database
FAISS

Backend
FastAPI
Uvicorn

Frontend
Streamlit

Storage
sentence-transformers/all-MiniLM-L6-v2

📂 Project Structure

Food_delivery_agent/

├── api/
│   └── main.py
│
├── graph/
│   ├── day14_graph.py
│   ├── day15_graph.py
│   ├── day17_graph.py
│   └── ...
│
├── nodes/
│   ├── planner_node.py
│   ├── executor_node.py
│   ├── retriever_node.py
│   └── ...
│
├── state/
│   ├── planning_state.py
│   ├── rag_state.py
│   └── ...
│
├── rag/
│   ├── loader.py
│   ├── retriever.py
│   ├── splitter.py
│   ├── build_multi_pdf_index.py
│   └── ...
│
├── tools/
│   ├── menu_tools.py
│   └── tool_registry.py
│
├── llms/
│   ├── ollama_model.py
│   └── agent_llm.py
│
├── ui/
│   └── app.py
│
├── vector_store/
│
├── documents/
│
├── chat.db
│
└── README.md

⚙️ Installation
Clone Repository

📚 Learning Journey

This project was built progressively through:

Day 1  - State
Day 2  - Graphs
Day 3  - State Design
Day 4  - Debugging
Day 5  - Reducers
Day 6  - Messages
Day 7  - LLM Integration
Day 8  - Tools
Day 9  - Tool Calling
Day 10 - ToolNode
Day 11 - Memory
Day 12 - SQLite Persistence
Day 13 - Streaming
Day 14 - Multi-Agent Systems
Day 15 - Subgraphs
Day 16 - Basic RAG
Day 17 - Vector RAG
Day 18 - PDF Processing
Day 19 - Multi-Document Retrieval
Day 20 - Chat With Documents
Day 21 - FastAPI Backend
Day 22 - Streamlit Frontend
Day 23 - Planning Agent
Day 24 - Reflection Agent

🎯 Future Roadmap

Planned enhancements:
Conversational RAG
Cross Encoder Reranking
Long-Term Memory
Multi-Agent Collaboration
Human-in-the-Loop Systems
Agent Evaluation
Observability
Deployment


👨‍💻 Author

Built as a hands-on journey to learn and implement modern Agentic AI Systems, covering:

LangGraph
Agent Design
Tool Calling
Memory
RAG
Multi-Agent Frameworks
Planning Agents
Reflection Agents
FastAPI
Streamlit
Ollama

Goal: Learn how production-grade AI agents are built from the ground up. 🚀