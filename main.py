from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import joblib
import warnings

# Suppress harmless scikit-learn warnings
warnings.filterwarnings("ignore", message="X does not have valid feature names")

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 1. Load the trained model into memory
model = joblib.load("salary_model.pkl")

class AgeData(BaseModel):
    age: int

@app.post("/api/predict-salary")
async def predict_salary(data: AgeData):
    # 2. The model expects a 2D array, so we wrap the age in [[ ]]
    prediction = model.predict([[data.age]])
    
    # 3. Extract the number from the result array and round it
    estimated_salary = round(prediction[0], 2)
    
    print(f"Predicted salary for age {data.age} is ₹{estimated_salary}")
    
    # 4. Send the result back to React
    return {
        "status": "success", 
        "age": data.age,
        "predicted_salary": estimated_salary,
        "message": f"Predicted Salary: ₹{estimated_salary}"
    }