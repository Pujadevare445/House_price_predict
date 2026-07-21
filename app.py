import pickle
import numpy as np
from flask import Flask, render_template_string, request

app = Flask(__name__)

# Load the Linear Regression model
with open('Linear_model.pkl', 'rb') as f:
    model = pickle.load(f)

HTML_LAYOUT = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>🏡 Dream House Price Estimator ✨</title>
    <link href="https://fonts.googleapis.com/css2?family=Fredoka+One&family=Nunito:wght@400;600;700&display=swap" rel="stylesheet">
    <style>
        :root {
            --bg-gradient: linear-gradient(135deg, #a8edea 0%, #fed6e3 100%);
            --card-bg: rgba(255, 255, 255, 0.92);
            --primary-accent: #ff758c;
            --secondary-accent: #ff7eb3;
            --text-color: #4a4a4a;
        }

        * {
            box-sizing: border-box;
            margin: 0;
            padding: 0;
            font-family: 'Nunito', sans-serif;
        }

        body {
            background: var(--bg-gradient);
            min-height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
            padding: 30px 15px;
            overflow-x: hidden;
            position: relative;
        }

        /* Floating Animated Elements */
        .shape {
            position: absolute;
            background: rgba(255, 255, 255, 0.45);
            border-radius: 50%;
            animation: float 9s infinite ease-in-out;
            pointer-events: none;
            z-index: 1;
        }

        @keyframes float {
            0%, 100% { transform: translateY(0) scale(1) rotate(0deg); }
            50% { transform: translateY(-35px) scale(1.08) rotate(180deg); }
        }

        .container {
            background: var(--card-bg);
            backdrop-filter: blur(12px);
            border-radius: 30px;
            padding: 40px 30px;
            width: 100%;
            max-width: 850px;
            box-shadow: 0 20px 40px rgba(255, 117, 140, 0.2);
            border: 4px solid #ffffff;
            z-index: 2;
            animation: popIn 0.6s cubic-bezier(0.175, 0.885, 0.32, 1.275);
        }

        @keyframes popIn {
            0% { transform: scale(0.85); opacity: 0; }
            100% { transform: scale(1); opacity: 1; }
        }

        h1 {
            font-family: 'Fredoka One', cursive;
            color: var(--primary-accent);
            text-align: center;
            font-size: 2.3rem;
            margin-bottom: 25px;
            text-shadow: 2px 2px 0px #ffffff;
        }

        .grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
            gap: 16px;
        }

        .input-group {
            display: flex;
            flex-direction: column;
        }

        label {
            font-weight: 700;
            color: var(--text-color);
            margin-bottom: 6px;
            font-size: 0.88rem;
        }

        input {
            padding: 12px 14px;
            border: 2px solid #ffd3b6;
            border-radius: 16px;
            outline: none;
            transition: all 0.3s ease;
            background: #ffffff;
            font-size: 0.95rem;
        }

        input:focus {
            border-color: var(--primary-accent);
            box-shadow: 0 0 12px rgba(255, 117, 140, 0.3);
            transform: translateY(-2deg);
        }

        .btn-submit {
            grid-column: 1 / -1;
            margin-top: 15px;
            padding: 16px;
            background: var(--primary-accent);
            color: #ffffff;
            border: none;
            border-radius: 20px;
            font-family: 'Fredoka One', cursive;
            font-size: 1.25rem;
            cursor: pointer;
            transition: all 0.3s ease;
            box-shadow: 0 8px 20px rgba(255, 117, 140, 0.4);
        }

        .btn-submit:hover {
            background: var(--secondary-accent);
            transform: translateY(-3deg) scale(1.01);
            box-shadow: 0 12px 25px rgba(255, 117, 140, 0.6);
        }

        .result-box {
            margin-top: 25px;
            padding: 20px;
            background: #ffffff;
            border-radius: 20px;
            text-align: center;
            border: 3px dashed var(--primary-accent);
            animation: bounce 0.5s ease;
        }

        @keyframes bounce {
            0%, 100% { transform: translateY(0); }
            50% { transform: translateY(-8px); }
        }

        .result-box h2 {
            font-family: 'Fredoka One', cursive;
            color: var(--primary-accent);
            font-size: 1.8rem;
        }
    </style>
</head>
<body>

    <!-- Cute Floating Background Circles -->
    <div class="shape" style="width: 100px; height: 100px; top: 10%; left: 6%; animation-duration: 8s;"></div>
    <div class="shape" style="width: 140px; height: 140px; top: 70%; left: 85%; animation-duration: 12s;"></div>
    <div class="shape" style="width: 70px; height: 70px; top: 82%; left: 12%; animation-duration: 7s;"></div>

    <div class="container">
        <h1>🏡 Dream House Estimator ✨</h1>
        <form action="/predict" method="post">
            <div class="grid">
                <div class="input-group">
                    <label>Bedrooms</label>
                    <input type="number" step="any" name="f1" required placeholder="e.g. 3">
                </div>
                <div class="input-group">
                    <label>Bathrooms</label>
                    <input type="number" step="any" name="f2" required placeholder="e.g. 2">
                </div>
                <div class="input-group">
                    <label>Living Area (sqft)</label>
                    <input type="number" step="any" name="f3" required placeholder="e.g. 2000">
                </div>
                <div class="input-group">
                    <label>Lot Area (sqft)</label>
                    <input type="number" step="any" name="f4" required placeholder="e.g. 5000">
                </div>
                <div class="input-group">
                    <label>Floors</label>
                    <input type="number" step="any" name="f5" required placeholder="e.g. 2">
                </div>
                <div class="input-group">
                    <label>Waterfront Present (0/1)</label>
                    <input type="number" step="any" name="f6" required placeholder="0 or 1">
                </div>
                <div class="input-group">
                    <label>Number of Views</label>
                    <input type="number" step="any" name="f7" required placeholder="e.g. 0">
                </div>
                <div class="input-group">
                    <label>House Condition (1-5)</label>
                    <input type="number" step="any" name="f8" required placeholder="e.g. 3">
                </div>
                <div class="input-group">
                    <label>House Grade (1-13)</label>
                    <input type="number" step="any" name="f9" required placeholder="e.g. 7">
                </div>
                <div class="input-group">
                    <label>Area Above Basement</label>
                    <input type="number" step="any" name="f10" required placeholder="e.g. 1500">
                </div>
                <div class="input-group">
                    <label>Basement Area</label>
                    <input type="number" step="any" name="f11" required placeholder="e.g. 500">
                </div>
                <div class="input-group">
                    <label>Built Year</label>
                    <input type="number" step="any" name="f12" required placeholder="e.g. 1995">
                </div>
                <div class="input-group">
                    <label>Renovation Year</label>
                    <input type="number" step="any" name="f13" required placeholder="e.g. 0">
                </div>
                <div class="input-group">
                    <label>Renovated Lot Area</label>
                    <input type="number" step="any" name="f14" required placeholder="e.g. 4500">
                </div>
                <div class="input-group">
                    <label>Schools Nearby</label>
                    <input type="number" step="any" name="f15" required placeholder="e.g. 3">
                </div>
                <div class="input-group">
                    <label>Distance to Airport</label>
                    <input type="number" step="any" name="f16" required placeholder="e.g. 15">
                </div>

                <button type="submit" class="btn-submit">✨ Estimate Valuation ✨</button>
            </div>
        </form>

        {% if prediction_text %}
            <div class="result-box">
                <h2>🎉 {{ prediction_text }} 🎉</h2>
            </div>
        {% endif %}
    </div>

</body>
</html>
"""

@app.route('/')
def home():
    return render_template_string(HTML_LAYOUT)

@app.route('/predict', methods=['POST'])
def predict():
    features = [float(request.form[f'f{i}']) for i in range(1, 17)]
    final_features = [np.array(features)]
    
    prediction = model.predict(final_features)
    output = round(prediction[0], 2)

    return render_template_string(HTML_LAYOUT, prediction_text=f'Estimated Valuation: ${output:,.2f}')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
