try:
    import streamlit
    print("Streamlit imported successfully version:", streamlit.__version__)
except Exception as e:
    print("Error importing streamlit:", e)
