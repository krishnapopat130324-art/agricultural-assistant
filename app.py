from flask import Flask, request, jsonify, render_template_string
from flask_cors import CORS
import os
import json
import random
import requests

app = Flask(__name__)
CORS(app)

# ============================================================
# MODERN HTML TEMPLATE WITH CITY SEARCH
# ============================================================

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>KrishiVaani - Agricultural Assistant</title>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">
    <style>
        /* ===== RESET & BASE ===== */
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body {
            font-family: 'Inter', -apple-system, sans-serif;
            background: #f0f4f0;
            color: #1a2a1a;
            min-height: 100vh;
            padding: 20px;
        }

        /* ===== CONTAINER ===== */
        .container { max-width: 1200px; margin: 0 auto; }

        /* ===== HEADER ===== */
        header {
            background: linear-gradient(135deg, #1a472a, #2d6a4f);
            border-radius: 24px;
            padding: 40px 50px;
            margin-bottom: 30px;
            display: flex;
            justify-content: space-between;
            align-items: center;
            flex-wrap: wrap;
            gap: 20px;
            box-shadow: 0 20px 60px rgba(26, 71, 42, 0.3);
        }
        .logo-section { display: flex; align-items: center; gap: 15px; }
        .logo-icon {
            font-size: 2.8rem;
            background: rgba(255,255,255,0.15);
            width: 60px;
            height: 60px;
            border-radius: 16px;
            display: flex;
            align-items: center;
            justify-content: center;
        }
        .logo-text h1 {
            color: #fff;
            font-size: 2rem;
            font-weight: 800;
            letter-spacing: -0.5px;
        }
        .logo-text p {
            color: rgba(255,255,255,0.7);
            font-size: 0.95rem;
            font-weight: 400;
        }
        .status-badge {
            background: rgba(255,255,255,0.15);
            padding: 10px 20px;
            border-radius: 50px;
            color: #fff;
            font-size: 0.85rem;
            font-weight: 500;
            display: flex;
            align-items: center;
            gap: 10px;
            backdrop-filter: blur(10px);
        }
        .status-dot {
            width: 10px;
            height: 10px;
            background: #4caf50;
            border-radius: 50%;
            animation: pulse 2s infinite;
        }
        @keyframes pulse {
            0%, 100% { opacity: 1; transform: scale(1); }
            50% { opacity: 0.5; transform: scale(0.8); }
        }

        /* ===== GRID ===== */
        .grid {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 30px;
            margin-bottom: 30px;
        }
        @media (max-width: 900px) { .grid { grid-template-columns: 1fr; } }

        /* ===== CARDS ===== */
        .card {
            background: #ffffff;
            border-radius: 20px;
            padding: 30px;
            box-shadow: 0 4px 20px rgba(0,0,0,0.06);
            border: 1px solid rgba(0,0,0,0.04);
            transition: transform 0.2s, box-shadow 0.2s;
        }
        .card:hover {
            transform: translateY(-2px);
            box-shadow: 0 8px 40px rgba(0,0,0,0.08);
        }
        .card-header {
            display: flex;
            align-items: center;
            gap: 12px;
            margin-bottom: 16px;
        }
        .card-header .icon {
            font-size: 1.8rem;
            width: 44px;
            height: 44px;
            background: #e8f5e9;
            border-radius: 12px;
            display: flex;
            align-items: center;
            justify-content: center;
        }
        .card-header h2 {
            font-size: 1.2rem;
            font-weight: 700;
            color: #1a2a1a;
        }
        .card-header p {
            color: #5a7a5a;
            font-size: 0.9rem;
            font-weight: 400;
            margin-top: 2px;
        }

        /* ===== UPLOAD ===== */
        .upload-area {
            border: 2px dashed #c8dcc8;
            border-radius: 16px;
            padding: 30px 20px;
            text-align: center;
            cursor: pointer;
            transition: all 0.3s;
            background: #f8fbf8;
        }
        .upload-area:hover {
            border-color: #2d6a4f;
            background: #f0f8f0;
        }
        .upload-area .icon-big { font-size: 3rem; display: block; margin-bottom: 10px; }
        .upload-area p { color: #3a5a3a; font-weight: 500; }
        .upload-area small { color: #8aaa8a; font-size: 0.8rem; }
        .upload-area img {
            max-width: 100%;
            max-height: 180px;
            border-radius: 12px;
            margin-top: 12px;
        }

        /* ===== BUTTONS ===== */
        .btn-primary {
            width: 100%;
            padding: 14px;
            background: linear-gradient(135deg, #1a472a, #2d6a4f);
            color: white;
            border: none;
            border-radius: 12px;
            font-size: 1rem;
            font-weight: 600;
            cursor: pointer;
            margin-top: 16px;
            transition: all 0.3s;
            font-family: 'Inter', sans-serif;
        }
        .btn-primary:hover {
            transform: translateY(-2px);
            box-shadow: 0 8px 30px rgba(26, 71, 42, 0.35);
        }
        .btn-primary:disabled {
            opacity: 0.5;
            cursor: not-allowed;
            transform: none;
        }

        /* ===== RESULT ===== */
        .result-box {
            margin-top: 16px;
            padding: 20px;
            background: #f8fbf8;
            border-radius: 12px;
            border-left: 4px solid #2d6a4f;
            display: none;
        }
        .result-box p { margin: 6px 0; color: #2a4a2a; }
        .result-box strong { color: #1a2a1a; }

        /* ===== CHAT ===== */
        .chat-container {
            border-radius: 16px;
            overflow: hidden;
            border: 1px solid #e8f0e8;
            background: #fafcfa;
        }
        .chat-history {
            height: 220px;
            overflow-y: auto;
            padding: 16px;
            display: flex;
            flex-direction: column;
            gap: 10px;
        }
        .msg {
            display: flex;
            gap: 12px;
            max-width: 90%;
            animation: slideUp 0.3s ease;
        }
        .msg.bot { align-self: flex-start; }
        .msg.user { align-self: flex-end; flex-direction: row-reverse; }
        .msg-avatar {
            width: 34px;
            height: 34px;
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            flex-shrink: 0;
            font-size: 1rem;
        }
        .msg.bot .msg-avatar { background: #e8f5e9; }
        .msg.user .msg-avatar { background: #1a472a; color: white; }
        .msg-content {
            padding: 12px 16px;
            border-radius: 14px;
            font-size: 0.9rem;
            line-height: 1.6;
        }
        .msg.bot .msg-content {
            background: white;
            border: 1px solid #e8f0e8;
            color: #1a2a1a;
        }
        .msg.user .msg-content {
            background: #1a472a;
            color: white;
        }
        @keyframes slideUp {
            from { opacity: 0; transform: translateY(10px); }
            to { opacity: 1; transform: translateY(0); }
        }

        .chat-input {
            display: flex;
            gap: 10px;
            padding: 14px 16px;
            border-top: 1px solid #e8f0e8;
            background: white;
        }
        .chat-input input {
            flex: 1;
            padding: 12px 16px;
            background: #f5f8f5;
            border: 1px solid #e0ece0;
            border-radius: 12px;
            color: #1a2a1a;
            font-family: 'Inter', sans-serif;
            font-size: 0.9rem;
            transition: border 0.2s;
        }
        .chat-input input:focus {
            outline: none;
            border-color: #2d6a4f;
        }
        .chat-input input::placeholder { color: #8aaa8a; }
        .btn-send {
            padding: 12px 20px;
            background: #1a472a;
            color: white;
            border: none;
            border-radius: 12px;
            font-weight: 600;
            cursor: pointer;
            transition: all 0.3s;
            font-family: 'Inter', sans-serif;
        }
        .btn-send:hover { background: #2d6a4f; }

        /* ===== INFO GRID ===== */
        .info-grid {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 30px;
            margin-bottom: 30px;
        }
        @media (max-width: 600px) { .info-grid { grid-template-columns: 1fr; } }

        .info-card {
            background: white;
            border-radius: 20px;
            padding: 24px 28px;
            box-shadow: 0 4px 20px rgba(0,0,0,0.04);
            border: 1px solid rgba(0,0,0,0.04);
            display: flex;
            align-items: center;
            gap: 20px;
        }
        .info-card .icon-big { font-size: 2.2rem; }
        .info-card .info-content h3 {
            font-size: 0.85rem;
            font-weight: 600;
            color: #5a7a5a;
            text-transform: uppercase;
            letter-spacing: 0.5px;
            margin-bottom: 4px;
        }
        .info-card .info-content p {
            font-size: 0.95rem;
            font-weight: 500;
            color: #1a2a1a;
            margin: 2px 0;
        }
        .info-card .info-content small {
            color: #8aaa8a;
            font-size: 0.8rem;
        }
        .weather-loading {
            color: #8aaa8a;
            font-size: 0.85rem;
        }
        
        /* ===== CITY SEARCH ===== */
        .city-search {
            display: flex;
            gap: 10px;
            margin-top: 10px;
            flex-wrap: wrap;
        }
        .city-search input {
            flex: 1;
            padding: 10px 14px;
            background: #f5f8f5;
            border: 1px solid #e0ece0;
            border-radius: 12px;
            color: #1a2a1a;
            font-family: 'Inter', sans-serif;
            font-size: 0.9rem;
            min-width: 120px;
            transition: border 0.2s;
        }
        .city-search input:focus {
            outline: none;
            border-color: #2d6a4f;
        }
        .city-search input::placeholder {
            color: #8aaa8a;
        }
        .city-search button {
            padding: 10px 20px;
            background: #1a472a;
            color: white;
            border: none;
            border-radius: 12px;
            font-weight: 600;
            cursor: pointer;
            transition: all 0.3s;
            font-family: 'Inter', sans-serif;
            white-space: nowrap;
        }
        .city-search button:hover {
            background: #2d6a4f;
        }
        
        .quick-cities {
            display: flex;
            gap: 8px;
            margin-top: 8px;
            flex-wrap: wrap;
        }
        .quick-cities button {
            padding: 5px 14px;
            background: #e8f5e9;
            border: 1px solid #c8dcc8;
            border-radius: 20px;
            font-size: 0.8rem;
            cursor: pointer;
            font-family: 'Inter', sans-serif;
            transition: all 0.2s;
            color: #1a2a1a;
        }
        .quick-cities button:hover {
            background: #c8e6c9;
            border-color: #2d6a4f;
        }

        /* ===== FOOTER ===== */
        footer {
            text-align: center;
            padding: 24px;
            background: white;
            border-radius: 20px;
            box-shadow: 0 4px 20px rgba(0,0,0,0.04);
        }
        footer p { color: #5a7a5a; font-weight: 500; }
        footer small { color: #8aaa8a; }

        /* ===== SCROLLBAR ===== */
        ::-webkit-scrollbar { width: 6px; }
        ::-webkit-scrollbar-track { background: #f0f4f0; }
        ::-webkit-scrollbar-thumb { background: #c8dcc8; border-radius: 10px; }
        ::-webkit-scrollbar-thumb:hover { background: #a8c8a8; }
    </style>
</head>
<body>
    <div class="container">
        <!-- HEADER -->
        <header>
            <div class="logo-section">
                <div class="logo-icon">🌾</div>
                <div class="logo-text">
                    <h1>KrishiVaani</h1>
                    <p>Your AI Agricultural Assistant</p>
                </div>
            </div>
            <div class="status-badge">
                <span class="status-dot"></span>
                System Active
            </div>
        </header>

        <!-- MAIN GRID -->
        <div class="grid">
            <!-- DISEASE DETECTION -->
            <div class="card">
                <div class="card-header">
                    <div class="icon">🔬</div>
                    <div>
                        <h2>Disease Detection</h2>
                        <p>Upload a leaf photo for instant diagnosis</p>
                    </div>
                </div>

                <div class="upload-area" id="uploadArea">
                    <input type="file" id="imageInput" accept="image/*" hidden>
                    <div id="uploadPrompt">
                        <span class="icon-big">📷</span>
                        <p>Tap to upload a leaf photo</p>
                        <small>Supports: JPG, PNG, JPEG</small>
                    </div>
                    <img id="previewImage" style="display:none; max-width:100%; border-radius:12px;">
                </div>

                <button class="btn-primary" id="analyzeBtn" onclick="analyzeDisease()" disabled>
                    🔍 Analyze Disease
                </button>

                <div class="result-box" id="diseaseResult">
                    <p><strong>🌿 Disease:</strong> <span id="diseaseName">-</span></p>
                    <p><strong>📊 Confidence:</strong> <span id="diseaseConfidence">-</span></p>
                    <p><strong>💊 Treatment:</strong> <span id="diseaseTreatment">-</span></p>
                </div>
            </div>

            <!-- CHAT -->
            <div class="card">
                <div class="card-header">
                    <div class="icon">💬</div>
                    <div>
                        <h2>AI Agricultural Advisor</h2>
                        <p>Ask any farming-related question</p>
                    </div>
                </div>

                <div class="chat-container">
                    <div class="chat-history" id="chatHistory">
                        <div class="msg bot">
                            <div class="msg-avatar">🌾</div>
                            <div class="msg-content">
                                Namaste! I'm KrishiVaani. Ask me about crops, pests, weather, or market prices!
                            </div>
                        </div>
                    </div>
                    <div class="chat-input">
                        <input type="text" id="chatInput" placeholder="Type your question..." 
                               onkeypress="if(event.key==='Enter') sendMessage()">
                        <button class="btn-send" onclick="sendMessage()">Send</button>
                    </div>
                </div>
            </div>
        </div>

        <!-- WEATHER & MARKET -->
        <div class="info-grid">
            <div class="info-card">
                <div class="icon-big">🌤️</div>
                <div class="info-content">
                    <h3>📍 Weather</h3>
                    <div id="weatherDisplay">
                        <p class="weather-loading">⏳ Detecting your location...</p>
                    </div>
                    <!-- City Search Bar -->
                    <div class="city-search">
                        <input type="text" id="cityInput" placeholder="Enter city name..." 
                               onkeypress="if(event.key==='Enter') searchCity()">
                        <button onclick="searchCity()">🔍 Search</button>
                    </div>
                    <!-- Quick Cities -->
                    <div class="quick-cities">
                        <button onclick="loadWeatherWithCity('Delhi')">Delhi</button>
                        <button onclick="loadWeatherWithCity('Mumbai')">Mumbai</button>
                        <button onclick="loadWeatherWithCity('Bangalore')">Bangalore</button>
                        <button onclick="loadWeatherWithCity('Chennai')">Chennai</button>
                        <button onclick="loadWeatherWithCity('Kolkata')">Kolkata</button>
                        <button onclick="loadWeatherWithCity('Hyderabad')">Hyderabad</button>
                        <button onclick="loadWeatherWithCity('Pune')">Pune</button>
                        <button onclick="loadWeatherWithCity('Ahmedabad')">Ahmedabad</button>
                        <button onclick="loadWeatherWithCity('London')">London</button>
                        <button onclick="loadWeatherWithCity('New York')">New York</button>
                    </div>
                </div>
            </div>
            <div class="info-card">
                <div class="icon-big">🏪</div>
                <div class="info-content">
                    <h3>Market Prices</h3>
                    <p><span id="cropName">Wheat</span></p>
                    <p>₹<span id="minPrice">2,200</span> – ₹<span id="maxPrice">2,400</span> / quintal</p>
                    <small>Avg: ₹<span id="avgPrice">2,300</span></small>
                </div>
            </div>
        </div>

        <!-- FOOTER -->
        <footer>
            <p>🌾 KrishiVaani — Free & Open Source Agricultural Assistant</p>
            <small>Built with Flask · AI-Powered · Open Source</small>
        </footer>
    </div>

    <script>
        // ============================================================
        // CITY SEARCH FUNCTION
        // ============================================================
        
        function searchCity() {
            const input = document.getElementById('cityInput');
            const city = input.value.trim();
            if (city) {
                loadWeatherWithCity(city);
                input.value = '';
            }
        }

        // ============================================================
        // GET USER'S LOCATION USING BROWSER GEOLOCATION
        // ============================================================
        
        function getLocationFromBrowser() {
            return new Promise((resolve, reject) => {
                if (navigator.geolocation) {
                    navigator.geolocation.getCurrentPosition(
                        (position) => {
                            resolve({
                                lat: position.coords.latitude,
                                lon: position.coords.longitude
                            });
                        },
                        (error) => {
                            reject('Browser location denied: ' + error.message);
                        },
                        { 
                            enableHighAccuracy: true,
                            timeout: 10000,
                            maximumAge: 0
                        }
                    );
                } else {
                    reject('Geolocation not supported by this browser');
                }
            });
        }

        async function getCityFromIP() {
            try {
                const response = await fetch('/api/detect_location');
                const data = await response.json();
                if (data.success) {
                    return data.city;
                }
                return null;
            } catch {
                return null;
            }
        }

        async function loadWeather() {
            const display = document.getElementById('weatherDisplay');
            
            // Try browser geolocation FIRST (most accurate)
            try {
                display.innerHTML = `<p class="weather-loading">📍 Getting your exact location...</p>`;
                const coords = await getLocationFromBrowser();
                display.innerHTML = `<p class="weather-loading">📍 Fetching weather for your location...</p>`;
                await fetchWeatherForCoords(coords.lat, coords.lon, display);
                return;
            } catch (error) {
                console.log('Browser location failed:', error);
            }
            
            // If browser location fails, try IP detection
            try {
                display.innerHTML = `<p class="weather-loading">📍 Detecting location from IP...</p>`;
                let city = await getCityFromIP();
                if (city) {
                    await fetchWeatherForCity(city, display);
                    return;
                }
            } catch {
                // Both methods failed
            }
            
            // If all fails, show manual selection
            display.innerHTML = `
                <p class="weather-loading">⚠️ Could not detect your location automatically.</p>
                <p style="font-size:0.85rem; color:#5a7a5a;">Search for a city above or select from below:</p>
            `;
        }

        async function loadWeatherWithCity(city) {
            const display = document.getElementById('weatherDisplay');
            display.innerHTML = `<p class="weather-loading">📍 Fetching weather for ${city}...</p>`;
            await fetchWeatherForCity(city, display);
        }

        async function fetchWeatherForCity(city, display) {
            try {
                const response = await fetch(`/api/weather?city=${encodeURIComponent(city)}`);
                const data = await response.json();
                updateWeatherDisplay(data, display);
            } catch (error) {
                display.innerHTML = `<p class="weather-loading">⚠️ Error loading weather for ${city}</p>`;
            }
        }

        async function fetchWeatherForCoords(lat, lon, display) {
            try {
                const response = await fetch(`/api/weather?lat=${lat}&lon=${lon}`);
                const data = await response.json();
                updateWeatherDisplay(data, display);
            } catch (error) {
                display.innerHTML = `<p class="weather-loading">⚠️ Error loading weather</p>`;
            }
        }

        function updateWeatherDisplay(data, display) {
            if (data.success) {
                display.innerHTML = `
                    <p>📍 ${data.location}</p>
                    <p>🌡️ ${data.temperature}</p>
                    <p>💧 ${data.humidity}</p>
                    <p>🌤️ ${data.condition}</p>
                    <small>Wind: ${data.wind || 'N/A'}</small>
                `;
            } else {
                display.innerHTML = `<p class="weather-loading">⚠️ ${data.error || 'Could not load weather'}</p>`;
            }
        }

        // Load weather when page loads
        loadWeather();

        // ============================================================
        // UPLOAD
        // ============================================================
        const uploadArea = document.getElementById('uploadArea');
        const imageInput = document.getElementById('imageInput');
        const preview = document.getElementById('previewImage');
        const uploadPrompt = document.getElementById('uploadPrompt');
        const analyzeBtn = document.getElementById('analyzeBtn');

        uploadArea.addEventListener('click', () => imageInput.click());

        imageInput.addEventListener('change', function(e) {
            const file = this.files[0];
            if (file) {
                const reader = new FileReader();
                reader.onload = function(event) {
                    preview.src = event.target.result;
                    preview.style.display = 'block';
                    uploadPrompt.style.display = 'none';
                    analyzeBtn.disabled = false;
                };
                reader.readAsDataURL(file);
            }
        });

        // ============================================================
        // DISEASE DETECTION
        // ============================================================
        async function analyzeDisease() {
            const file = imageInput.files[0];
            if (!file) return;

            analyzeBtn.textContent = '⏳ Analyzing...';
            analyzeBtn.disabled = true;

            const formData = new FormData();
            formData.append('image', file);

            try {
                const response = await fetch('/api/analyze', {
                    method: 'POST',
                    body: formData
                });
                const data = await response.json();

                const resultBox = document.getElementById('diseaseResult');
                resultBox.style.display = 'block';

                document.getElementById('diseaseName').textContent = data.disease || 'Unknown';
                document.getElementById('diseaseConfidence').textContent = data.confidence + '%' || 'N/A';
                document.getElementById('diseaseTreatment').textContent = data.treatment || 'Consult local expert';
            } catch (error) {
                alert('Error: ' + error.message);
            } finally {
                analyzeBtn.textContent = '🔍 Analyze Disease';
                analyzeBtn.disabled = false;
            }
        }

        // ============================================================
        // CHAT
        // ============================================================
        async function sendMessage() {
            const input = document.getElementById('chatInput');
            const message = input.value.trim();
            if (!message) return;

            addMessage(message, 'user');
            input.value = '';

            try {
                const response = await fetch('/api/chat', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ message: message })
                });
                const data = await response.json();
                addMessage(data.response || 'Sorry, I had an error.', 'bot');
            } catch (error) {
                addMessage('Error: ' + error.message, 'bot');
            }
        }

        function addMessage(text, sender) {
            const history = document.getElementById('chatHistory');
            const div = document.createElement('div');
            div.className = 'msg ' + sender;
            div.innerHTML = `
                <div class="msg-avatar">${sender === 'bot' ? '🌾' : '👨‍🌾'}</div>
                <div class="msg-content">${text}</div>
            `;
            history.appendChild(div);
            history.scrollTop = history.scrollHeight;
        }
    </script>
</body>
</html>
"""

# ============================================================
# API ENDPOINTS
# ============================================================

@app.route('/')
def home():
    return render_template_string(HTML_TEMPLATE)

@app.route('/api/detect_location', methods=['GET'])
def detect_location():
    """Detect user's city from IP address (fallback)"""
    try:
        services = [
            'https://ipapi.co/json/',
            'https://ip-api.com/json/',
            'https://geojs.io/v1/ip/geo.json'
        ]
        
        for service in services:
            try:
                response = requests.get(service, timeout=3)
                if response.status_code == 200:
                    data = response.json()
                    
                    city = data.get('city') or data.get('city_name') or ''
                    region = data.get('region') or data.get('region_name') or data.get('state') or ''
                    country = data.get('country_name') or data.get('country') or ''
                    
                    if city:
                        location = f"{city}, {region}" if region else city
                        return jsonify({
                            'success': True,
                            'city': location,
                            'full_location': f"{city}, {region}, {country}" if country else location
                        })
            except:
                continue
        
        return jsonify({'success': False, 'error': 'Could not detect location'})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/weather', methods=['GET'])
def get_weather():
    """Get REAL weather from wttr.in (free, no API key needed)"""
    try:
        city = request.args.get('city', '')
        lat = request.args.get('lat', '')
        lon = request.args.get('lon', '')
        
        # Build URL based on what's available
        if lat and lon:
            url = f"https://wttr.in/{lat},{lon}?format=%l|%t|%h|%w|%C"
        elif city:
            url = f"https://wttr.in/{city}?format=%l|%t|%h|%w|%C"
        else:
            url = "https://wttr.in/Delhi?format=%l|%t|%h|%w|%C"
        
        print(f"Weather URL: {url}")
        
        response = requests.get(url, timeout=10)
        
        if response.status_code == 200:
            parts = response.text.strip().split('|')
            
            if len(parts) >= 5:
                location = parts[0].strip()
                temperature = parts[1].strip()
                humidity = parts[2].strip()
                wind = parts[3].strip()
                condition = parts[4].strip()
                
                return jsonify({
                    'success': True,
                    'location': location,
                    'temperature': temperature,
                    'humidity': humidity,
                    'wind': wind,
                    'condition': condition
                })
            else:
                return jsonify({'success': False, 'error': 'Invalid weather data'})
        else:
            return jsonify({'success': False, 'error': f'Weather API returned {response.status_code}'})
            
    except requests.exceptions.Timeout:
        return jsonify({'success': False, 'error': 'Weather request timed out'})
    except requests.exceptions.ConnectionError:
        return jsonify({'success': False, 'error': 'Cannot connect to weather service'})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/analyze', methods=['POST'])
def analyze_disease():
    """Mock disease detection"""
    try:
        if 'image' not in request.files:
            return jsonify({'error': 'No image uploaded'}), 400

        diseases = [
            ('Tomato Late Blight', 92.5, 'Apply chlorothalonil or mancozeb fungicides. Remove infected leaves.'),
            ('Potato Early Blight', 87.3, 'Use disease-free seeds. Rotate crops. Apply protective fungicides.'),
            ('Apple Scab', 91.8, 'Apply myclobutanil fungicides. Remove fallen leaves.'),
            ('Healthy Plant', 96.2, 'No treatment needed. Maintain good agricultural practices.'),
            ('Corn Common Rust', 88.7, 'Apply azoxystrobin fungicides. Plant resistant hybrids.'),
            ('Grape Black Rot', 90.1, 'Remove infected parts. Apply protective fungicides.'),
        ]

        disease, confidence, treatment = random.choice(diseases)

        return jsonify({
            'disease': disease,
            'confidence': confidence,
            'treatment': treatment
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/chat', methods=['POST'])
def chat():
    """Smart chat responses"""
    try:
        data = request.get_json()
        message = data.get('message', '').lower()

        responses = {
            'hello': 'Hello! How can I assist with your farming needs today? 🌱',
            'hi': 'Hi there! Ask me about crops, pests, weather, or market prices!',
            'weather': 'Check the weather card below for real-time updates! 🌤️',
            'crop': 'I can help with many crops! Wheat, rice, tomato, potato, onion, and more.',
            'tomato': '🍅 Tomatoes need 6-8 hours of sunlight. Watch for early and late blight!',
            'potato': '🥔 Potatoes prefer well-drained soil. Rotate crops to prevent diseases.',
            'wheat': '🌾 Wheat grows best in cool weather. Plant in early spring or fall.',
            'rice': '🍚 Rice needs plenty of water. Grow in flooded fields or well-irrigated areas.',
            'pest': '🐛 Try Integrated Pest Management (IPM): use beneficial insects first, then chemicals.',
            'fertilizer': 'NPK (Nitrogen, Phosphorus, Potassium) is essential for plant growth.',
            'irrigation': '💧 Drip irrigation saves up to 50% water compared to flood irrigation.',
            'organic': '🌱 Compost and vermicompost improve soil fertility naturally!',
            'market': '💰 Wheat: ₹2,200-2,400/qtl. Tomato: ₹1,200-1,600/qtl. Rice: ₹1,800-2,000/qtl.',
            'help': 'I can help with: 🌾 Crops | 🐛 Pests | 🌤️ Weather | 💰 Market | 🌱 Organic Farming',
        }

        reply = "🌾 I'm here to help! Try asking about: crops, pests, weather, market prices, or organic farming."

        for key, value in responses.items():
            if key in message:
                reply = value
                break

        return jsonify({'response': reply})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)