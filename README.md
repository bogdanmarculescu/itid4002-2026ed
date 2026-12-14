# Hello API
 
## Setup
    python -m venv .venv
    python3 -m venv .venv #Might be needed if python is not found
    source .venv/bin/activate      # Windows: .venv\Scripts\activate
    pip install -r requirements.txt
 
## Run
    uvicorn main:app --reload
    streamlit run streamlit_client/streamlit_client.py
 
## Try it
- http://127.0.0.1:8000/hello/Bogdan
- http://127.0.0.1:8000/employees/happy/7
- Interactive docs: http://127.0.0.1:8000/docs
 