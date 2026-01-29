import sys
import streamlit.web.cli as stcli

if __name__ == '__main__':
    print("Starting Streamlit App via Python Wrapper...")
    sys.argv = ["streamlit", "run", "app/main.py", "--server.port=8501", "--server.address=127.0.0.1", "--server.headless=true"]
    sys.exit(stcli.main())
