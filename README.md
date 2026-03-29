🤖 AI Knowledge Copilot: Selenium Automation Assistant
An advanced Retrieval-Augmented Generation (RAG) pipeline that transforms static technical documentation into an interactive, intelligent expert assistant. This system is grounded in the "Test Automation Using Selenium WebDriver with Java" guide by Navneesh Garg, allowing users to query complex automation concepts using natural language.

🚀 Project Overview
This project was built to master the core components of modern AI systems. Unlike standard LLMs, this "Copilot" uses a private knowledge base to provide accurate, document-backed answers, significantly reducing "hallucinations".

🛠️ Technical Stack (100% Free & Local)
LLM: Llama 3.3-70b-versatile via Groq Cloud API for high-speed, high-intelligence reasoning.

Embeddings: HuggingFace all-MiniLM-L6-v2 for local, CPU-based vectorization.

Vector Store: FAISS (Facebook AI Similarity Search) for efficient similarity matching.

Orchestration: LangChain for managing the document loading, splitting, and retrieval chain.

Document Processing: PyPDFLoader for handling complex PDF layouts.

📂 Key Features
Document Grounding: Answers are derived strictly from the provided PDF, ensuring facts like the Adactin HotelApp URL (www.adactin.com/HotelApp/) are retrieved accurately.

Recursive Chunking: Breaks large manuals (44+ pages) into 1,000-character segments to maintain precise context during retrieval.

Hybrid Support: Seamlessly detects and processes both .txt and .pdf formats.

Zero-Cost Infrastructure: Leveraging local embeddings and free API tiers for a production-grade solution at zero cost.

⚙️ Setup & Installation
Clone the Repository:

Bash
git clone https://github.com/YOUR_USERNAME/AI-Knowledge-Copilot.git
cd AI-Knowledge-Copilot
Install Dependencies:

Bash
pip install -r requirements.txt
Configure Environment:
Create a .env file in the root directory and add your Groq API Key:

Code snippet
GROQ_API_KEY=your_api_key_here
Run the Assistant:

Bash
python main.py
🧠 Skills Demonstrated
Vector Database Management: Implementing FAISS for semantic search.

Prompt Engineering: Designing system prompts to enforce document-based answering.

DevOps for AI: Managing secret keys with .env and version control with professional .gitignore practices.
