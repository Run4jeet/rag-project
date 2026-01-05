
📚 RAG Service – Production-Ready GenAI Application

A Retrieval-Augmented Generation (RAG) service built with FastAPI, LangChain, FAISS, and HuggingFace, containerized with Docker, and deployed on AWS EC2 / ECS-ready architecture.

This project demonstrates a real-world GenAI backend with:
	•	offline vector indexing
	•	fast startup
	•	scalable deployment
	•	cloud-ready architecture

⸻

🏗️ Architecture Overview

Client / Browser
        ↓
Application Load Balancer (HTTP / HTTPS)
        ↓
FastAPI (Docker container)
        ↓
FAISS Vector Store (local disk)
        ↓
HuggingFace LLM

Key Design Principles
	•	Offline indexing (no heavy work at startup)
	•	Stateless API
	•	Immutable Docker image
	•	Cloud-ready (ECS / ALB compatible)

⸻

🚀 Features
	•	📄 Load and process PDF documents
	•	✂️ Chunk documents using recursive text splitting
	•	🧠 Generate embeddings using HuggingFace models
	•	🔍 Semantic search using FAISS
	•	🤖 RAG-based question answering
	•	⚡ Fast API startup (no re-indexing)
	•	🐳 Fully Dockerized
	•	☁️ AWS-ready deployment

⸻

🛠️ Tech Stack

Layer	Technology
API	FastAPI
LLM	HuggingFace (chat models)
Embeddings	HuggingFace Embeddings
Vector Store	FAISS
Orchestration	LangChain
Container	Docker
Cloud	AWS EC2 / ALB (ECS-ready)


⸻

📂 Project Structure

rag-project/
├── api/
│   └── main.py          # FastAPI entry point
├── app/
│   ├── loader.py        # PDF loading
│   ├── chunker.py       # Text chunking
│   ├── embeddings.py   # Embedding model
│   ├── vector_store.py # FAISS loading
│   ├── rag_chain.py    # RAG chain creation
│   └── build_faiss.py  # Offline FAISS builder
├── data/
│   ├── sqs.pdf
│   └── faiss_index/
│       ├── index.faiss
│       └── index.pkl
├── Dockerfile
├── requirements.txt
└── README.md


⸻

🔑 Environment Variables

Variable	Description
DATA_PATH	Path to PDF file
HUGGINGFACEHUB_API_TOKEN	HuggingFace API token


⸻

🧠 Offline FAISS Index Build (One-Time)

FAISS indexing is done once, outside the API runtime.

docker run --rm \
  -v /home/ec2-user/data:/app/data \
  -e DATA_PATH=data/sqs.pdf \
  kartikey2030/rag-service:v10 \
  python app/build_faiss.py

Expected output:

FAISS index built successfully 🎉


⸻

▶️ Run the API

docker run -d \
  --name rag-service \
  -p 8000:8000 \
  -v /home/ec2-user/data:/app/data \
  -e DATA_PATH=data/sqs.pdf \
  -e HUGGINGFACEHUB_API_TOKEN=hf_xxxxx \
  kartikey2030/rag-service:v10


⸻

🌐 API Endpoints

Health Check

GET /health

Response:

{
  "status": "ok",
  "rag_ready": true
}


⸻

Ask a Question

POST /ask

Request:

{
  "question": "Summarize the document"
}

Response:

{
  "answer": "..."
}


⸻

Swagger UI

GET /docs

Interactive API documentation.

⸻

☁️ AWS Deployment Notes
	•	Designed for EC2 + ALB
	•	Easily portable to ECS (EC2 launch type)
	•	FAISS stored on local disk
	•	ALB handles:
	•	HTTPS
	•	Health checks
	•	Traffic routing

⸻

❓ Why Not Fargate?
	•	FAISS requires persistent low-latency storage
	•	Fargate has ephemeral storage
	•	ECS on EC2 is the correct choice for this architecture

⸻

🔮 Future Enhancements
	•	✅ Move FAISS to EFS for multi-instance scaling
	•	✅ Add HTTPS via ACM
	•	✅ Add authentication & rate limiting
	•	✅ Angular / React frontend
	•	✅ Replace FAISS with managed vector DB
	•	✅ Autoscaling via ECS

⸻

🧠 Key Learnings
	•	Build embeddings offline
	•	Keep API stateless
	•	Use Docker images as immutable artifacts
	•	Let the cloud handle scaling & security

⸻

👨‍💻 Author

Built as part of a hands-on GenAI learning journey toward:
	•	Full-stack AI engineering
	•	Cloud-native architecture
	•	Solution / GenAI Architect role

⸻

📜 License

MIT (or your preferred license)

⸻

