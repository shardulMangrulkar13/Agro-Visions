# AI-Powered Crop Yield Prediction & Recommondation

## Folder Structure
- data/india_crop_yield.csv : Dataset
- train_model.py : Train model and save crop_model.pkl
- main.py : FastAPI backend
- app.py : Streamlit frontend
- requirements.txt : Python packages

## How to Run

1. Install dependencies:
   pip install -r requirements.txt

2. Train model:
   python train_model.py

3. Run backend (optional):
   uvicorn main:app --reload

4. Run frontend:
   streamlit run app.py

5. Open browser and interact with UI.
