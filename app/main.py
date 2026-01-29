import streamlit as st
import sys
import os

# Add src to python path so we can import modules
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.ingestion.ingestion import load_uploaded_file
from src.processing.preprocessing import count_lines, clean_code
from src.analysis.analysis import StaticAnalyzer
from src.rag.rag_engine import RAGEngine
from src.llm.llm_engine import LLMReviewer

# Initialize Engines (Cached to avoid re-loading on every rerun)
@st.cache_resource
def get_rag_engine():
    # Use fake embeddings by default if no API key to avoid errors for user immediately
    # In production, toggle this based on env or checking key
    use_fake = os.getenv("OPENAI_API_KEY") is None
    return RAGEngine(use_fake_embeddings=use_fake)

@st.cache_resource
def get_llm_reviewer():
    fake_mode = os.getenv("OPENAI_API_KEY") is None
    return LLMReviewer(fake_mode=fake_mode)

rag_engine = get_rag_engine()
llm_reviewer = get_llm_reviewer()

st.set_page_config(
    page_title="Automated Code Review System",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for "Rich Aesthetics"
st.markdown("""
<style>
    .main {
        background-color: #f8f9fa;
    }
    .stButton>button {
        background-color: #2e7d32;
        color: white;
        border-radius: 8px;
        border: none;
        padding: 10px 24px;
        font-weight: bold;
        transition: all 0.3s ease;
    }
    .stButton>button:hover {
        background-color: #1b5e20;
        box-shadow: 0 4px 8px rgba(0,0,0,0.2);
    }
    h1, h2, h3 {
        font-family: 'Inter', sans-serif;
        color: #1a1a1a;
    }
    .report-card {
        background-color: white;
        padding: 20px;
        border-radius: 12px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.08);
        margin-bottom: 20px;
        border-left: 5px solid #2e7d32;
    }
    .code-block {
        font-family: 'Fira Code', monospace;
    }
</style>
""", unsafe_allow_html=True)

st.title("🤖 Automated Code Review System")
st.markdown("### AI-Powered Code Analysis & Security Review")

# Sidebar
with st.sidebar:
    st.header("📂 Project Context")
    if st.button("🔄 Rebuild Knowledge Base"):
        with st.spinner("Indexing standards..."):
            rag_engine.build_index("data/knowledge_base")
            st.success("Knowledge Base Updated!")

    st.markdown("---")
    st.header("📥 Upload Code")
    uploaded_file = st.file_uploader("Choose a source file", type=['py', 'js', 'java', 'cpp'])
    
    st.markdown("---")
    st.header("⚙️ Settings")
    run_static = st.checkbox("Run Static Analysis", value=True)
    run_ai = st.checkbox("Run AI Review (LLM)", value=True)
    language = st.selectbox("Language", ["Python", "JavaScript", "Java", "C++"])
    
    st.info("💡 Tip: Add your OPENAI_API_KEY to .env for real AI responses.")

def display_pylint_issues(issues):
    if not issues:
        st.success("✅ No static analysis issues found!")
        return

    st.markdown("#### 🔍 Static Analysis Report")
    for issue in issues:
        severity = issue.get("type", "info")
        # Color mapping used in expander header
        icon = "🔴" if severity in ["error", "fatal"] else "jw" if severity == "warning" else "🔵"
        
        with st.expander(f"{icon} Line {issue.get('line')}: {issue.get('symbol')} ({severity})"):
            st.markdown(f"**Message:** {issue.get('message')}")
            st.code(f"ID: {issue.get('message-id')}\nObject: {issue.get('obj')}", language="text")

if uploaded_file:
    # 1. Ingestion
    code_content = load_uploaded_file(uploaded_file)
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.subheader("📝 Source Code")
        st.code(code_content, language=language.lower())
        
        lines = count_lines(code_content)
        st.caption(f"Lines of Code: {lines}")

    with col2:
        st.subheader("📊 Review Analysis")
        
        if st.button("🚀 Start Review"):
            with st.spinner("Analyzing code..."):
                # 2. Preprocessing
                cleaned_code = clean_code(code_content)
                
                # 3. Static Analysis
                if run_static and language == "Python":
                    analyzer = StaticAnalyzer()
                    issues = analyzer.analyze(cleaned_code, language="Python")
                    display_pylint_issues(issues)
                elif run_static:
                    st.warning(f"Static analysis not fully supported for {language} yet.")
                
                # 4. LLM & RAG Review
                if run_ai:
                    st.markdown("---")
                    st.markdown("#### 🧠 AI Code Review")
                    
                    # Retrieval
                    status_text = st.empty()
                    status_text.text("Retrieving context...")
                    context_docs = rag_engine.retrieve(cleaned_code)
                    
                    status_text.text("Generating insights...")
                    review_result = llm_reviewer.review_code(cleaned_code, context_docs)
                    status_text.empty()
                    
                    st.markdown(review_result)
else:
    st.info("👈 Upload a file from the sidebar to begin.")

