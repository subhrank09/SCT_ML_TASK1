# from flask import Flask, request, jsonify
# import joblib
# import numpy as np

# app = Flask(__name__)
# model = joblib.load('house_price_model.pkl')

# @app.route('/predict', methods=['POST'])
# def predict():
#     data = request.get_json(force=True)
    
#     # Extract features using correct keys
#     YrSold = data['YrSold']
#     MoSold = data['MoSold']
#     LotArea = data['LotArea']
#     BedroomAbvGr = data['BedroomAbvGr']
#     GrLivArea = data['GrLivArea']
    
#     # Predict using the model
#     prediction = model.predict(np.array([[YrSold, MoSold, LotArea, BedroomAbvGr, GrLivArea]]))
    
#     # Return prediction as JSON
#     return jsonify({'predicted_price': prediction[0]})

# if __name__ == '__main__':
#     app.run(debug=True)


from flask import Flask, request, jsonify, render_template_string, redirect, url_for
import joblib
import numpy as np

app = Flask(__name__)

# Load your trained model once
model = joblib.load('house_price_model.pkl')

# Mapping feature columns to user-friendly display names
feature_names = {
    'YrSold': 'Year Sold',
    'MoSold': 'Month Sold',
    'LotArea': 'Lot Area (sqft)',
    'BedroomAbvGr': 'Number of Bedrooms',
    'GrLivArea': 'Above Ground Living Area (sqft)'
}

# Home page with creative info and Predict button
@app.route('/')
def home():
    html_content = '''
    <!DOCTYPE html>
    <html lang="en">
    <head>
    <title>🏡 House Whisperer 3000 - Predict Your Dream Home’s Price! 💰</title>
    <style>
      body { font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; background: #f0f8ff; color: #34495e; text-align: center; padding: 3em; }
      h1 { font-size: 3em; color: #2c3e50; }
      p { font-size: 1.3em; max-width: 700px; margin: 0.5em auto 2em auto; }
      .btn {
        background-color: #27ae60; 
        color: white; 
        padding: 1em 3em; 
        font-size: 1.4em; 
        border-radius: 8px; 
        border: none; 
        cursor: pointer; 
        box-shadow: 0 4px 12px rgba(39, 174, 96, 0.6);
        transition: background-color 0.3s ease;
        text-decoration: none;
      }
      .btn:hover { background-color: #2ecc71; }
      .features {
        margin-top: 2em;
        display: inline-block;
        text-align: left;
        background: #ecf0f1;
        padding: 1.5em 2em;
        border-radius: 10px;
        box-shadow: 0 0 15px rgba(0,0,0,0.1);
      }
      .features h2 { margin-top: 0; color: #16a085; }
      .features ul { list-style-type: square; }
    </style>
    </head>
    <body>
      <h1>🏡 House Whisperer 3000</h1>
      <p>
        Unlock the secrets of your dream home's value with our smart, ML-powered predictor!  
        Built with precision, this model takes into account key home features to estimate a market price that's tailored just for you.
      </p>

      <a href="{{ url_for('predict') }}" class="btn">Predict House Price 🏠💵</a>

      <div class="features">
        <h2>Model Features Used for Prediction:</h2>
        <ul>
          {% for key, label in feature_names.items() %}
            <li><strong>{{ label }}</strong> ({{ key }})</li>
          {% endfor %}
        </ul>
      </div>

      <p style="margin-top:3em; font-size:0.9em; color: #7f8c8d;">
        This predictor is based on a linear regression model trained on Ames Housing Dataset features.
      </p>
    </body>
    </html>
    '''
    return render_template_string(html_content, feature_names=feature_names)


# GET + POST route for prediction page
@app.route('/predict', methods=['GET', 'POST'])
def predict():
    prediction = None
    error = None

    if request.method == 'POST':
        try:
            # Extract form fields and convert to appropriate types
            YrSold = int(request.form['YrSold'])
            MoSold = int(request.form['MoSold'])
            LotArea = float(request.form['LotArea'])
            BedroomAbvGr = int(request.form['BedroomAbvGr'])
            GrLivArea = float(request.form['GrLivArea'])

            # Prepare features for model
            features = np.array([[YrSold, MoSold, LotArea, BedroomAbvGr, GrLivArea]])

            # Run prediction
            pred = model.predict(features)[0]
            prediction = f"${pred:,.2f}"
        except Exception as e:
            error = f"Error in prediction: {str(e)}"

    # Render the form template with prediction or errors
    html_form = '''
    <!DOCTYPE html>
    <html lang="en">
    <head>
    <title>Predict Your House Price - House Whisperer 3000</title>
    <style>
      body { font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; background: #fff9f2; color: #34495e; text-align: center; padding: 3em; }
      h1 { font-size: 2.8em; color: #d35400; }
      form { 
        background: #f39c12; 
        padding: 2em; 
        border-radius: 15px; 
        display: inline-block; 
        box-shadow: 0 8px 30px rgba(243, 156, 18, 0.6);
        max-width: 380px;
      }
      label {
        display: block;
        margin-top: 1em;
        font-weight: 600;
        font-size: 1.1em;
        color: #2c3e50;
      }
      input[type=number], input[type=text] {
        margin-top: 0.3em;
        width: 100%;
        padding: 0.6em;
        border: none;
        border-radius: 8px;
        box-sizing: border-box;
        font-size: 1em;
      }
      button {
        margin-top: 2em; 
        padding: 1em 2em; 
        background-color: #e67e22; 
        color: white; 
        font-size: 1.3em; 
        font-weight: 700;
        border-radius: 12px; 
        border: none; 
        cursor: pointer; 
        box-shadow: 0 5px 15px rgba(230, 126, 34, 0.8);
        transition: background-color 0.3s ease;
        width: 100%;
      }
      button:hover {
        background-color: #d35400;
      }
      .result, .error {
        margin-top: 1.5em;
        font-size: 1.4em;
        font-weight: 700;
      }
      .result {
        color: #27ae60;
      }
      .error {
        color: #c0392b;
      }
      .note {
        margin-top: 2em;
        font-size: 0.9em;
        color: #7f8c8d;
      }
      a.home-link {
        display: inline-block;
        margin-top: 3em;
        font-size: 1em;
        color: #2980b9;
        text-decoration: none;
        font-weight: 600;
      }
      a.home-link:hover {
        text-decoration: underline;
      }
    </style>
    </head>
    <body>
      <h1>Predict Your House Price 🏠💰</h1>
      <form method="post" action="{{ url_for('predict') }}">
        {% for key, label in feature_names.items() %}
          <label for="{{ key }}">{{ label }}:</label>
          <input name="{{ key }}" id="{{ key }}" type="number" step="any" placeholder="Enter {{ label }}" required>
        {% endfor %}

        <button type="submit">Predict Price</button>
      </form>

      {% if prediction %}
        <div class="result">Estimated Price: {{ prediction }}</div>
      {% elif error %}
        <div class="error">{{ error }}</div>
      {% endif %}

      <a href="{{ url_for('home') }}" class="home-link">← Back to Home</a>

      <p class="note">Note: Please enter realistic values matching your property details.</p>
    </body>
    </html>
    '''

    return render_template_string(html_form, feature_names=feature_names, prediction=prediction, error=error)


if __name__ == '__main__':
    # Run the app in debug mode with reloader for development
    app.run(debug=True)
