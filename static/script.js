// State
let currentLanguage = 'en';
let isRecording = false;
let recognition = null;

// Initialize
document.addEventListener('DOMContentLoaded', function() {
    // Setup file upload
    const uploadArea = document.getElementById('uploadArea');
    const imageInput = document.getElementById('imageInput');
    
    uploadArea.addEventListener('click', () => imageInput.click());
    
    imageInput.addEventListener('change', function(e) {
        const file = this.files[0];
        if (file) {
            const reader = new FileReader();
            reader.onload = function(event) {
                const preview = document.getElementById('previewImage');
                preview.src = event.target.result;
                preview.style.display = 'block';
                document.querySelector('.upload-prompt').style.display = 'none';
                document.getElementById('analyzeBtn').disabled = false;
            };
            reader.readAsDataURL(file);
        }
    });
    
    // Load weather and market data
    fetchWeather();
    fetchMandiPrices();
    
    // Setup voice recognition
    if ('webkitSpeechRecognition' in window || 'SpeechRecognition' in window) {
        const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
        recognition = new SpeechRecognition();
        recognition.lang = 'hi-IN';
        recognition.continuous = false;
        recognition.interimResults = false;
        
        recognition.onresult = function(event) {
            const transcript = event.results[0][0].transcript;
            document.getElementById('chatInput').value = transcript;
            sendMessage();
        };
        
        recognition.onerror = function(event) {
            console.error('Voice error:', event.error);
            const voiceBtn = document.getElementById('voiceBtn');
            voiceBtn.classList.remove('recording');
            voiceBtn.textContent = '🎤';
            isRecording = false;
        };
    }
});

// Language Selection
function setLanguage(lang) {
    currentLanguage = lang;
    document.querySelectorAll('.language-selector button').forEach(btn => btn.classList.remove('active'));
    event.target.classList.add('active');
    
    // Update chat welcome message
    const messages = {
        'en': 'Namaste! I\'m KrishiVaani. Ask me about farming, pests, irrigation, or market prices.',
        'hi': 'नमस्ते! मैं कृषि वाणी हूँ। मुझसे खेती, कीट, सिंचाई या बाजार भाव के बारे में पूछें।',
        'gu': 'નમસ્તે! હું કૃષિ વાણી છું. મારાથી ખેતી, જીવાત, સિંચાઈ અથવા બજાર ભાવ વિશે પૂછો.',
        'ta': 'வணக்கம்! நான் கிருஷி வாணி. விவசாயம், பூச்சிகள், நீர்ப்பாசனம் அல்லது சந்தை விலைகள் பற்றி கேளுங்கள்.'
    };
    
    const welcomeMsg = document.querySelector('.message.bot .message-content');
    if (welcomeMsg && messages[lang]) {
        welcomeMsg.textContent = messages[lang];
    }
}

// Disease Analysis
async function analyzeDisease() {
    const fileInput = document.getElementById('imageInput');
    const file = fileInput.files[0];
    
    if (!file) {
        alert('Please upload an image first!');
        return;
    }
    
    const btn = document.getElementById('analyzeBtn');
    btn.textContent = 'Analyzing...';
    btn.disabled = true;
    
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
        
        document.getElementById('diseaseStatus').textContent = data.status || 'Unknown';
        document.getElementById('diseaseStatus').className = 'result-status ' + (data.status === 'Healthy' ? 'healthy' : 'diseased');
        document.getElementById('diseaseName').textContent = data.disease || 'Unknown';
        document.getElementById('diseaseConfidence').textContent = data.confidence + '%' || 'N/A';
        document.getElementById('diseaseTreatment').textContent = data.treatment || 'Consult local expert';
        document.getElementById('diseasePrevention').textContent = data.prevention || 'Practice good agricultural practices';
        
    } catch (error) {
        alert('Error analyzing disease: ' + error.message);
    } finally {
        btn.textContent = 'Analyze Disease';
        btn.disabled = false;
    }
}

// Chat
async function sendMessage() {
    const input = document.getElementById('chatInput');
    const message = input.value.trim();
    
    if (!message) return;
    
    // Add user message
    addMessage(message, 'user');
    input.value = '';
    
    // Show typing indicator
    const typingMsg = addMessage('Typing...', 'bot', true);
    
    try {
        const response = await fetch('/api/chat', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ message: message })
        });
        
        const data = await response.json();
        
        // Remove typing message
        typingMsg.remove();
        
        // Add bot response
        if (data.success) {
            addMessage(data.response, 'bot');
        } else {
            addMessage('Sorry, I encountered an error. Please try again.', 'bot');
        }
        
        // Text-to-speech for bot response
        if (data.success && data.response) {
            speakText(data.response);
        }
        
    } catch (error) {
        typingMsg.remove();
        addMessage('Error: ' + error.message, 'bot');
    }
}

function addMessage(text, sender, isTyping = false) {
    const chatHistory = document.getElementById('chatHistory');
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${sender}`;
    
    if (isTyping) {
        messageDiv.id = 'typingIndicator';
    }
    
    messageDiv.innerHTML = `
        <span class="message-icon">${sender === 'bot' ? '🌾' : '👨‍🌾'}</span>
        <div class="message-content">${text}</div>
    `;
    
    chatHistory.appendChild(messageDiv);
    chatHistory.scrollTop = chatHistory.scrollHeight;
    
    return messageDiv;
}

function handleKeyPress(event) {
    if (event.key === 'Enter') {
        sendMessage();
    }
}

// Voice Input
function startVoiceInput() {
    if (!recognition) {
        alert('Voice recognition is not supported in your browser.');
        return;
    }
    
    const voiceBtn = document.getElementById('voiceBtn');
    
    if (isRecording) {
        recognition.stop();
        voiceBtn.classList.remove('recording');
        voiceBtn.textContent = '🎤';
        isRecording = false;
        return;
    }
    
    recognition.start();
    voiceBtn.classList.add('recording');
    voiceBtn.textContent = '⏹️';
    isRecording = true;
}

// Text-to-Speech
function speakText(text) {
    if ('speechSynthesis' in window) {
        const utterance = new SpeechSynthesisUtterance(text);
        utterance.lang = currentLanguage === 'en' ? 'en-US' : 'hi-IN';
        utterance.rate = 0.9;
        utterance.pitch = 1;
        speechSynthesis.speak(utterance);
    }
}

// Weather
async function fetchWeather(location = 'Delhi') {
    try {
        const response = await fetch(`/api/weather?location=${location}`);
        const data = await response.json();
        
        const weatherContent = document.getElementById('weatherContent');
        if (data.error) {
            weatherContent.innerHTML = `<p>⚠️ ${data.error}</p>`;
        } else {
            weatherContent.innerHTML = `
                <p>📍 ${data.location || 'Unknown'}</p>
                <p>🌡️ ${data.temperature || 'N/A'}</p>
                <p>💧 ${data.humidity || 'N/A'}</p>
                <p>🌤️ ${data.condition || 'N/A'}</p>
            `;
        }
    } catch (error) {
        document.getElementById('weatherContent').innerHTML = '<p>⚠️ Could not load weather</p>';
    }
}

// Market Prices
async function fetchMandiPrices(crop = 'wheat', location = 'Delhi') {
    try {
        const response = await fetch(`/api/mandi?crop=${crop}&location=${location}`);
        const data = await response.json();
        
        const mandiContent = document.getElementById('mandiContent');
        if (data.error) {
            mandiContent.innerHTML = `<p>⚠️ ${data.error}</p>`;
        } else {
            mandiContent.innerHTML = `
                <p>🌾 ${data.crop || 'N/A'}</p>
                <p>📍 ${data.location || 'N/A'}</p>
                <p>📈 Min: ${data.minimum_price || 'N/A'}</p>
                <p>📈 Max: ${data.maximum_price || 'N/A'}</p>
                <p>📊 Avg: ${data.average_price || 'N/A'}</p>
            `;
        }
    } catch (error) {
        document.getElementById('mandiContent').innerHTML = '<p>⚠️ Could not load market prices</p>';
    }
}

// Auto-refresh weather every 5 minutes
setInterval(() => fetchWeather(), 300000);