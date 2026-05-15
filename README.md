# ⚖️ Legal Ease – RAG Based Legal Assistant

An AI-powered legal assistant built using **Retrieval-Augmented Generation (RAG)** to help users analyze, search, and understand legal documents efficiently.

This project combines **Large Language Models (LLMs)**, **semantic search**, and **vector databases** to generate accurate, context-aware legal responses.

---

## 🚀 Features

- 📄 Upload and process legal PDF documents
- 🔍 Retrieval-Augmented Generation (RAG) pipeline
- 🧠 Context-aware legal question answering
- ⚡ Semantic search using vector embeddings
- 💬 Interactive chatbot interface
- 📚 Legal document summarization and analysis
- 🔐 Reduced hallucination using grounded responses

---

## 🛠️ Tech Stack

| Technology | Purpose |
|------------|----------|
| Python | Backend development |
| LangChain | RAG pipeline orchestration |
| FAISS / Vector DB | Semantic search |
| OpenAI / LLM APIs | Response generation |
| Streamlit | Frontend UI |
| PDF Processing Libraries | Document extraction |

---

## 📂 Project Structure

```bash
Legal-ease-rag-based/
│
├── app.py                 # Main application
├── requirements.txt       # Dependencies
├── data/                  # Legal documents
├── vectorstore/           # Stored embeddings
├── utils/                 # Helper functions
├── templates/             # UI templates
└── README.md
```

---

## ⚙️ Installation

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/abhisekkumar00/Legal-ease-rag-based.git
cd Legal-ease-rag-based
```

---

### 2️⃣ Create Virtual Environment

#### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

#### Linux / Mac

```bash
python3 -m venv venv
source venv/bin/activate
```

---

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file in the root directory and add:

```env
OPENAI_API_KEY=your_api_key
```

Optional:

```env
GROQ_API_KEY=your_key
HUGGINGFACEHUB_API_TOKEN=your_token
```

---

## ▶️ Run the Application

```bash
streamlit run app.py
```

Open in browser:

```bash
http://localhost:8501
```

---

## 🧠 How It Works

1. Upload legal PDF documents  
2. Extract and split text into chunks  
3. Generate embeddings using embedding models  
4. Store embeddings in vector database  
5. User asks legal questions  
6. Relevant chunks are retrieved  
7. LLM generates grounded legal responses  

---

## 📸 Demo

Add screenshots or GIFs here.

```md
![Demo Screenshot](images/demo.png)
```

---

## 🎯 Use Cases

- Legal document analysis
- Contract understanding
- Legal research assistant
- Case law retrieval
- Compliance support
- AI legal chatbot systems

---

## 📈 Future Improvements

- Multi-document querying
- Citation generation
- OCR support for scanned PDFs
- Multi-language support
- Cloud deployment
- Better legal reasoning models

---

## 🤝 Contributing

Contributions are welcome!

### Steps:

1. Fork the repository
2. Create a new branch

```bash
git checkout -b feature-name
```

3. Commit your changes

```bash
git commit -m "Added new feature"
```

4. Push the branch

```bash
git push origin feature-name
```

5. Open a Pull Request

---

## 📜 License

This project is licensed under the MIT License.

---

## 👨‍💻 Author

**Abhishek Kumar**

- GitHub: [abhisekkumar00](https://github.com/abhisekkumar00)
- Repository: [Legal-ease-rag-based](https://github.com/abhisekkumar00/Legal-ease-rag-based)

---

## ⭐ Support

If you found this project useful, please consider giving it a ⭐ on GitHub!
