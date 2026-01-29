# Automated Code Review System 🤖

A comprehensive Automated Code Review System using NLP, Static Analysis, and Large Language Models (LLM) to provide actionable feedback, security checks, and refactoring suggestions.

## 🚀 Features
- **Static Analysis**: syntax checking and linting (Pylint integration).
- **AI Code Review**: Semantic analysis using LLMs (OpenAI GPT / CodeLlama).
- **RAG Integration**: Retrieval-Augmented Generation for context-aware reviews based on project standards.
- **Rich UI**: Interactive Streamlit dashboard with "Rich Aesthetics".
- **Docker Ready**: Easy deployment using Docker and Docker Compose.

## 🛠️ Installation

### Prerequisites
- Python 3.9+
- Docker (optional)
- OpenAI API Key (optional, Mock mode available)

### Local Setup
1. **Clone the repository** (if applicable)
2. **Create a virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # Windows: venv\Scripts\activate
   ```
3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
4. **Environment Setup**:
   Copy `.env.example` to `.env` and add your API key:
   ```bash
   cp .env.example .env
   ```

### Running the App
**Windows Users (Easy)**:
Double-click `run_app.bat` or run:
```cmd
run_app.bat --install
```

**Manual Method**:
```bash
streamlit run app/main.py
```

## 🐳 Docker Deployment
1. Build and run with Docker Compose:
   ```bash
   docker-compose up --build
   ```
2. Access the app at `http://localhost:8501`.

## 📂 Project Structure
- `app/`: Frontend (Streamlit) logic.
- `src/`: Core backend modules.
  - `ingestion/`: Code reading logic.
  - `analysis/`: Static analysis wrappers.
  - `rag/`: Vector database and retrieval.
  - `llm/`: LLM interaction handling.
- `data/`: Knowledge base and vector indices.
- `tests/`: Unit and integration tests.

## 📝 Usage
1. Open the web interface.
2. Upload a component file (`.py`, `.js`, etc.).
3. View **Static Analysis** results for immediate syntax/linting errors.
4. Click **Start Review** to get AI-powered insights on bugs, security, and refactoring.
5. (Optional) Update the "Project Context" in the sidebar to re-index your coding standards.
