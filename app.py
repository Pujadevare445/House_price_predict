import pickle
import numpy as np
from flask import Flask, render_template_string, request

app = Flask(__name__)

# Load the Linear Model
with open('Linear_model.pkl', 'rb') as f:
    model = pickle.load(f)

HTML_LAYOUT = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>🏠 Dream Home Architect & Valuer 🎨</title>
    <link href="https://fonts.googleapis.com/css2?family=Fredoka+One&family=Nunito:wght@400;600;700;800&display=swap" rel="stylesheet">
    <style>
        :root {
            --bg-gradient: linear-gradient(135deg, #a8edd9 0%, #fed6e3 50%, #d4fc79 100%);
            --card-bg: rgba(255, 255, 255, 0.88);
            --primary: #ff6b81;
            --accent-blue: #70a1ff;
            --accent-yellow: #ffa502;
            --text-dark: #2f3542;
        }

        * {
            box-sizing: border-box;
            margin: 0;
            padding: 0;
            font-family: 'Nunito', sans-serif;
        }

        body {
            background: var(--bg-gradient);
            background-size: 300% 300%;
            animation: gradientShift 12s ease infinite;
            min-height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
            padding: 40px 15px;
            overflow-x: hidden;
            position: relative;
        }

        @keyframes gradientShift {
            0% { background-position: 0% 50%; }
            50% { background-position: 100% 50%; }
            100% { background-position: 0% 50%; }
        }

        /* Animated Floating Background Shapes */
        .floating-shape {
            position: absolute;
            opacity: 0.6;
            pointer-events: none;
            z-index: 1;
            animation: float 8s infinite ease-in-out;
        }

        .house-icon-1 { top: 10%; left: 5%; font-size: 3rem; animation-duration: 7s; }
        .house-icon-2 { top: 75%; left: 88%; font-size: 4rem; animation-duration: 10s; }
        .cloud-1 { top: 15%; right: 8%; font-size: 3.5rem; animation-duration: 9s; }
        .cloud-2 { bottom: 10%; left: 8%; font-size: 3rem; animation-duration: 11s; }

        @keyframes float {
            0%, 100% { transform: translateY(0) rotate(0deg) scale(1); }
            50% { transform: translateY(-25px) rotate(10deg) scale(1.1); }
        }

        .container {
            background: var(--card-bg);
            backdrop-filter: blur(16px);
            border-radius: 35px;
            padding: 40px 35px;
            width: 100%;
            max-width: 900px;
            box-shadow: 0 25px 50px rgba(0, 0, 0, 0.1), inset 0 0 0 3px #ffffff;
            z-index: 2;
            animation: popIn 0.8s cubic-bezier(0.175, 0.885, 0.32, 1.275);
            position: relative;
        }

        @keyframes popIn {
            0% { transform: scale(0.8) translateY(40px); opacity: 0; }
            100% { transform: scale(1) translateY(0); opacity: 1; }
        }

        .header {
            text-align: center;
            margin-bottom: 30px;
        }

        h1 {
            font-family: 'Fredoka One', cursive;
            color: var(--primary);
            font-size: 2.5rem;
            text-shadow: 3px 3px 0px #ffffff;
            display: inline-block;
            letter-spacing: 1px;
        }

        .subtitle {
            color: var(--text-dark);
            font-weight: 700;
            font-size: 1rem;
            margin-top: 5px;
            opacity: 0.8;
        }

        .grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 18px;
        }

        .input-card {
            background: #ffffff;
            border-radius: 20px;
            padding: 14px 16px;
            border: 2px solid #f1f2f6;
            transition: all 0.3s cubic-bezier(0.25, 0.8, 0.25, 1);
            display: flex;
            flex-direction: column;
            box-shadow: 0 4px 10px rgba(0,0,0,0.03);
        }

        .input-card:hover, .input-card:focus-within {
            transform: translateY(-5deg) scale(1.02);
            border-color: var(--primary);
            box-shadow: 0 12px 20px rgba(255, 107, 129, 0.25);
        }

        label {
            font-weight: 800;
            color: var(--text-dark);
            font-size: 0.85rem;
            margin-bottom: 6px;
            display: flex;
            align-items: center;
            gap: 6px;
        }

        input {
            width: 100%;
            padding: 10px 12px;
            border: 2px solid #dfe4ea;
            border-radius: 12px;
            outline: none;
            font-size: 0.95rem;
            font-weight: 600;
            color: var(--text-dark);
            transition: border-color 0.3s ease;
        }

        input:focus {
            border-color: var(--accent-blue);
        }

        .btn-submit {
            grid-column: 1 / -1;
            margin-top: 20px;
            padding: 18px;
            background: linear-gradient(45deg, var(--primary), #ff4757);
            color: #ffffff;
            border: none;
            border-radius: 25px;
            font-family: 'Fredoka One', cursive;
            font-size: 1.4rem;
            cursor: pointer;
            transition: all 0.3s ease;
            box-shadow: 0 10px 25px rgba(255, 71, 87, 0.4);
            letter-spacing: 1px;
            position: relative;
            overflow: hidden;
        }

        .btn-submit:hover {
            transform: translateY(-4deg) scale(1.01);
            box-shadow: 0 15px 30px rgba(255, 71, 87, 0.6);
        }

        .btn-submit:active {
            transform: translateY(1deg);
        }

        .result-box {
            margin-top: 30px;
            padding: 25px;
            background: linear-gradient(135deg, #ffffff 0%, #f7f1e3 100%);
            border-radius: 25px;
            text-align: center;
            border: 4px dashed var(--accent-yellow);
            animation: bounceIn 0.6s cubic-bezier(0.175, 0.885, 0.32, 1.275);
            box-shadow: 0 10px 20px rgba(255, 165, 0, 0.15);
        }

        @keyframes bounceIn {
            0% { transform: scale(0.7); opacity: 0; }
            50% { transform: scale(1.05); }
            100% { transform: scale(1); opacity: 1; }
        }

        .result-box h2 {
            font-family: 'Fredoka One', cursive;
            color: var(--text-dark);
            font-size: 2rem;
        }

        .result-price {
            color: var(--primary);
            font-size: 2.4rem;
            display: block;
            margin-top: 5px;
        }
    </style>
</head>
<body>

    <!-- Cute Floating Decor Elements -->
    <div class="floating-shape house-icon-1">🏡</div>
    <div class="floating-shape house-icon-2">🏰</div>
    <div class="floating-shape cloud-1">☁️</div>
    <div class="floating-shape cloud-2">🌸</div>

    <div class="container">
        <div class="header">
            <h1>🏡 Dream House Designer & Valuer ✨</h1>
            <p class="subtitle">Customize your architectural specs to estimate real estate valuation</p>
        </div>

        <form action="/predict" method="post">
            <div class="grid">
                <div class="input-card">
                    <label>🛏️ Bedrooms</label>
                    <input type="number" step="any" name="f1" required placeholder="e.g. 3">
                </div>
                <div class="input-card">
                    <label>🛁 Bathrooms</label>
                    <input type="number" step="any" name="f2" required placeholder="e.g. 2">
                </div>
                <div class="input-card">
                    <label>📐 Living Area (sqft)</label>
                    <input type="number" step="any" name="f3" required placeholder="e.g. 2100">
                </div>
                <div class="input-card">
                    <label>🌳 Lot Area (sqft)</label>
                    <input type="number" step="any" name="f4" required placeholder="e.g. 5000">
                </div>
                <div class="input-card">
                    <label>🏢 Floors</label>
                    <input type="number" step="any" name="f5" required placeholder="e.g. 2">
                </div>
                <div class="input-card">
                    <label>🌊 Waterfront (0/1)</label>
                    <input type="number" step="any" name="f6" required placeholder="0 or 1">
                </div>
                <div class="input-card">
                    <label>👁️ Views Count</label>
                    <input type="number" step="any" name="f7" required placeholder="e.g. 1">
                </div>
                <div class="input-card">
                    <label>⭐ Condition (1-5)</label>
                    <input type="number" step="any" name="f8" required placeholder="e.g. 4">
                </div>
                <div class="input-card">
                    <label>🏆 Grade (1-13)</label>
                    <input type="number" step="any" name="f9" required placeholder="e.g. 8">
                </div>
                <div class="input-card">
                    <label>🏠 Above Basement Area</label>
                    <input type="number" step="any" name="f10" required placeholder="e.g. 1600">
                </div>
                <div class="input-card">
                    <label>📦 Basement Area</label>
                    <input type="number" step="any" name="f11" required placeholder="e.g. 500">
                </div>
                <div class="input-card">
                    <label>🔨 Built Year</label>
                    <input type="number" step="any" name="f12" required placeholder="e.g. 2005">
                </div>
                <div class="input-card">
                    <label>✨ Renovation Year</label>
                    <input type="number" step="any" name="f13" required placeholder="0 if none">
                </div>
                <div class="input-card">
                    <label>🏡 Renovated Lot Area</label>
                    <input type="number" step="any" name="f14" required placeholder="e.g. 4800">
                </div>
                <div class="input-card">
                    <label>🏫 Nearby Schools</label>
                    <input type="number" step="any" name="f15" required placeholder="e.g. 3">
                </div>
                <div class="input-card">
                    <label>✈️ Airport Dist. (km)</label>
                    <input type="number" step="any" name="f16" required placeholder="e.g. 12">
                </div>

                <button type="submit" class="btn-submit">✨ Calculate House Value ✨</button>
            </div>
        </form>

        {% if price %}
            <div class="result-box">
                <h2>🎉 Estimated House Value 🎉</h2>
                <span class="result-price">${{ price }}</span>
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
    # Extract inputs matching the model's 16 expected features
    features = [float(request.form[f'f{i}']) for i in range(1, 17)]
    final_features = [np.array(features)]
    
    # Predict using loaded model
    prediction = model.predict(final_features)
    formatted_price = f"{prediction[0]:,.2f}"

    return render_template_string(HTML_LAYOUT, price=formatted_price)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
