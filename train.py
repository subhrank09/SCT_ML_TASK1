import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error
import joblib

# Load data
df = pd.read_csv('train.csv')

# Choose feature columns that exist in your data
features = ['YrSold', 'MoSold', 'LotArea', 'BedroomAbvGr', 'GrLivArea']
X = df[features]
y = df['SalePrice']

# If there are missing values, fill or drop as needed (here, fill with zero)
X = X.fillna(0)

# Split data for simple validation
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train model
model = LinearRegression()
model.fit(X_train, y_train)

# Check performance
y_pred = model.predict(X_test)
print("Mean Squared Error:", mean_squared_error(y_test, y_pred))

# Save the model
joblib.dump(model, 'house_price_model.pkl')
