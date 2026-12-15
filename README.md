# Hello API
 
## Setup
    python -m venv .venv
    OR
    python3 -m venv .venv

    source .venv/bin/activate      # Windows: .venv\Scripts\activate
    pip install -r requirements.txt
 
## Run
    uvicorn main:app --reload
    streamlit run streamlit_client/streamlit_client.py   
 
## Try it
- http://127.0.0.1:8000/hello/Bogdan
- http://127.0.0.1:8000/employees/happy/7
- Interactive docs: http://127.0.0.1:8000/docs


Instructions for delivery can be found in [documentation/delivery_checklist.md](documentation/delivery_checklist.md)
 