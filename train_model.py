import pandas as pd
from sklearn.linear_model import LinearRegression
import warnings
import joblib

# Suppress a harmless scikit-learn warning about feature names
warnings.filterwarnings("ignore", message="X does not have valid feature names")

# 1. Load the data from your Excel file
print("Loading data...")
df = pd.read_csv("https://api.slingacademy.com/v1/sample-data/files/employees.csv")

# 2. Prepare the data
# X (features/inputs) must be a 2D array, so we use double brackets [['Age']]
# y (target/output) is a 1D array, so we use single brackets ['Salary']
X = df[['Age']] 
y = df['Salary']

# 3. Initialize and train the model
print("Training the model...")
model = LinearRegression()
model.fit(X, y)

# 4. Test the model with a new age
input_age = 35

# The model expects a 2D array for predictions, so we wrap the number in [[ ]]
predicted_salary = model.predict([[input_age]])

print(f"---")
print(f"Predicted salary for age {input_age} is: {predicted_salary[0]:.2f}")

joblib.dump(model, "salary_model.pkl")
print("Model saved successfully as salary_model.pkl!")