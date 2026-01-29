import sys
import os
import unittest

# Add src to python path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.ingestion.ingestion import load_file_content
from src.processing.preprocessing import clean_code, count_lines
from src.analysis.analysis import StaticAnalyzer
from src.rag.rag_engine import RAGEngine
from src.llm.llm_engine import LLMReviewer

class TestEndToEnd(unittest.TestCase):
    def test_ingestion_and_processing(self):
        # Create a dummy python file
        content = "def foo():\n    pass\n"
        cleaned = clean_code(content)
        self.assertEqual(cleaned, content.strip())
        self.assertEqual(count_lines(content), 2)

    def test_static_analysis(self):
        # Create a file with an issue (missing docstring C0111 is disabled in our config, let's try an error)
        # Actually our config disable C0111, C0103.
        # Let's try a syntax error
        bad_code = "def foo(\n"
        analyzer = StaticAnalyzer()
        issues = analyzer.analyze(bad_code)
        # Pylint generally reports fatal errors for syntax
        # issues should not be empty
        self.assertTrue(len(issues) > 0)
        print("Static Analysis Issues:", issues)

    def test_rag_and_llm_mock(self):
        # Test Mock Mode
        llm = LLMReviewer(fake_mode=True)
        review = llm.review_code("print('hello')", [])
        self.assertIn("Mock Mode", review)

        # Test RAG build (fast)
        rag = RAGEngine(use_fake_embeddings=True)
        # Create a dummy kb file if not exists
        if not os.path.exists("data/knowledge_base/test.md"):
            with open("data/knowledge_base/test.md", "w") as f:
                f.write("Test rule: Always say hello.")
        
        rag.build_index("data/knowledge_base")
        context = rag.retrieve("hello")
        self.assertIsNotNone(context)

if __name__ == '__main__':
    unittest.main()
