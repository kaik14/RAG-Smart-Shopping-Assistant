# RAG Smart Shopping Assistant (Learning Project)

This repository is a **learning project** created for study and practice only.  
It is **not** intended for production use.

## What It Does
This project demonstrates a simple Retrieval-Augmented Generation (RAG) workflow:
1. Upload a TXT file to build a small knowledge base.
2. Store text chunks as embeddings in a local Chroma vector database.
3. Ask questions in a chat UI and retrieve relevant chunks to answer them.

## Features
- Streamlit UI for file upload and Q&A
- RAG pipeline with Chroma vector store
- Local chat history storage
- Basic deduplication using MD5

## Project Structure
- `app_file_uploader.py`  
  Streamlit page for uploading TXT files and ingesting them into the knowledge base.
- `app_qa.py`  
  Streamlit chat page for asking questions and streaming answers.
- `knowledge_base.py`  
  Handles chunking, embedding, and writing vectors into Chroma.
- `rag.py`  
  Builds the RAG chain: retriever + prompt template + chat model + history.
- `vector_stores.py`  
  Wraps the Chroma vector store and exposes a retriever.
- `file_history_store.py`  
  Stores chat history locally as JSON files (per session).
- `config_data.py`  
  Central configuration: model names, chunk settings, Chroma path, etc.

## Quick Start
1. Install dependencies (example):
   - `streamlit`
   - `langchain`
   - `langchain-chroma`
   - `langchain-community`
2. Run the uploader:
   - `streamlit run app_file_uploader.py`
3. Run the Q&A app:
   - `streamlit run app_qa.py`

## Notes
- The content and code structure may change as part of ongoing learning.
- This project uses local persistence for the vector database and chat history.
- Use at your own discretion.

---

# RAG 智能购物助手（学习项目）

本仓库仅用于**学习与练习**，**不是**生产级项目。  
请勿直接用于生产环境。

## 功能概述
本项目演示一个简单的 RAG（检索增强生成）流程：
1. 上传 TXT 文件构建小型知识库。
2. 将文本切分后生成向量，存入本地 Chroma 向量库。
3. 在聊天界面中提问，检索相关内容后生成回答。

## 功能点
- Streamlit 文件上传与问答界面
- 基于 Chroma 的向量检索与 RAG 流程
- 本地会话历史保存
- 通过 MD5 做基础去重

## 项目结构
- `app_file_uploader.py`  
  上传 TXT 文件并写入知识库。
- `app_qa.py`  
  问答聊天页面，支持流式输出回答。
- `knowledge_base.py`  
  负责文本切分、向量化与写入 Chroma。
- `rag.py`  
  构建 RAG 链：检索 + 提示词 + 聊天模型 + 历史记录。
- `vector_stores.py`  
  封装 Chroma 向量库并提供检索器。
- `file_history_store.py`  
  本地 JSON 文件形式保存会话历史（按 session_id）。
- `config_data.py`  
  统一配置：模型名、切分参数、向量库路径等。

## 快速开始
1. 安装依赖（示例）：
   - `streamlit`
   - `langchain`
   - `langchain-chroma`
   - `langchain-community`
2. 启动上传服务：
   - `streamlit run app_file_uploader.py`
3. 启动问答服务：
   - `streamlit run app_qa.py`

## 说明
- 内容与结构可能会随着学习过程不断调整。
- 本项目使用本地持久化保存向量库与会话历史。
- 使用请自行评估风险。
