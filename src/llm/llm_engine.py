from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.messages import HumanMessage, SystemMessage
import os

class LLMReviewer:
    def __init__(self, model_name="gpt-3.5-turbo", fake_mode=False):
        self.fake_mode = fake_mode
        self.model_name = model_name
        
        if not self.fake_mode:
            # Ensure API Key is set or handle error
            if "OPENAI_API_KEY" not in os.environ and not fake_mode:
                 # Fallback to fake mode if no key (for demo safety)
                 print("Warning: OPENAI_API_KEY not found. Switching to Mock Mode.")
                 self.fake_mode = True

        if not self.fake_mode:
            self.llm = ChatOpenAI(model_name=model_name, temperature=0.2)

    def review_code(self, code, context_docs):
        """
        Reviews code using LLM with RAG context.
        """
        if self.fake_mode:
            return self._mock_review(code)
            
        context_str = "\n\n".join(context_docs)
        
        system_prompt = """You are an expert Senior Software Engineer and Code Reviewer.
        Your goal is to analyze the provided code for:
        1. Logical Bugs
        2. Security Vulnerabilities
        3. Performance Optimization
        4. Adherence to Coding Standards (Context provided below)
        
        Provide the output in valid Markdown format with clear headings.
        """
        
        user_prompt = f"""
        ### Context / Coding Standards:
        {context_str}
        
        ### Code to Review:
        ```
        {code}
        ```
        
        Please provide a detailed code review.
        """
        
        messages = [
            SystemMessage(content=system_prompt),
            HumanMessage(content=user_prompt)
        ]
        
        try:
            response = self.llm.invoke(messages)
            return response.content
        except Exception as e:
            return f"Error during LLM review: {e}"

    def _mock_review(self, code):
        """
        Returns a hardcoded mock review for demonstration purposes if no API key is present.
        """
        return """
### 🤖 AI Code Review (Mock Mode)

**Note:** This is a simulated response because no OpenAI API Key was detected.

#### 1. 🐛 Potential Bugs
- The code seems to lack error handling in the main execution block.
- Ensure inputs are validated before processing.

#### 2. 🛡️ Security Check
- No high-severity vulnerabilities detected in this snippet.
- *Recommendation:* Always sanitize user inputs.

#### 3. 🚀 Performance
- The logic appears linear O(N). Consider optimizing if dataset grows large.

#### 4. 📏 Refactoring Suggestions
```python
def improved_function():
    # Add type hinting
    pass
```
"""
