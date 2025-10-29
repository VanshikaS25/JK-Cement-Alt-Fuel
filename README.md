# JK-Cement-Alt-Fuel

### Download reuirements
```
pip install -r requirements.txt
```

## How to run app in local
#### For backend: 
```
cd backend
uvicorn main:app --reload
```

#### For Frontend
```
cd frontend
streamlit run app.py
```

## What is happening now:
Currently I have a hardcoded output inside that we are returning from api/ingestion.py


## TO DO
1. Make and train model
2. Uncomment lines from app/ingestion.py, it is taking data from data/random_forest_model.pkl
3. Create services accordingly
4. Integrate gemini api

## Current Structure
1. app/ingestion.py and recommendation.py -- for output
2. core folder -- contains all path variables
3. data folder -- contains pkl file
