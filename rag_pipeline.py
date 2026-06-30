import os
import json
import requests
from dotenv import load_dotenv
from sentence_transformers import SentenceTransformer
import faiss
import numpy as np
from gtts import gTTS

load_dotenv()

# ============================================================
# CONFIGURATION: LOCAL OLLAMA (100% Free, No API Key)
# ============================================================

# Ollama runs a local server at http://localhost:11434
OLLAMA_URL = "http://localhost:11434/api/generate"
OLLAMA_MODEL = "gemma2:2b"  # or "llama3.2:3b" or "mistral"

def get_ollama_response(prompt):
    """Send a prompt to local Ollama and get the response"""
    try:
        response = requests.post(
            OLLAMA_URL,
            json={
                "model": OLLAMA_MODEL,
                "prompt": prompt,
                "stream": False,
                "options": {
                    "temperature": 0.7,
                    "top_p": 0.9
                }
            }
        )
        
        if response.status_code == 200:
            return response.json().get("response", "I couldn't generate a response.")
        else:
            return f"Error: Ollama returned status code {response.status_code}"
    
    except requests.exceptions.ConnectionError:
        return "Error: Cannot connect to Ollama. Please make sure Ollama is running (ollama serve)."
    except Exception as e:
        return f"Error: {str(e)}"

# ============================================================
# RAG (Retrieval-Augmented Generation) Setup
# ============================================================

# Initialize Sentence Transformer for RAG
embedding_model = SentenceTransformer('all-MiniLM-L6-v2')

# Agricultural knowledge base (simplified RAG)
KNOWLEDGE_BASE = [
    {"id": 1, "text": "Crop rotation helps prevent soil depletion and reduces pest pressure. Rotate with legumes."},
    {"id": 2, "text": "Irrigation should be done early morning or late evening to reduce evaporation loss."},
    {"id": 3, "text": "Organic manure like compost and vermicompost improves soil fertility naturally."},
    {"id": 4, "text": "Mulching helps retain soil moisture and suppress weed growth."},
    {"id": 5, "text": "Integrated Pest Management (IPM) uses biological control before chemicals."},
    {"id": 6, "text": "NPK fertilizers provide Nitrogen, Phosphorus, and Potassium for plant growth."},
    {"id": 7, "text": "Drip irrigation saves up to 50% water compared to flood irrigation."},
    {"id": 8, "text": "Green manures like sunhemp and dhaincha add nitrogen to soil."},
    {"id": 9, "text": "Biological pest control uses beneficial insects like ladybugs and parasitic wasps."},
    {"id": 10, "text": "Soil pH between 6.0-7.5 is ideal for most crops. Add lime for acidic soil."}
]

def create_vector_store(knowledge):
    """Create FAISS vector store from knowledge base"""
    texts = [item['text'] for item in knowledge]
    embeddings = embedding_model.encode(texts)
    dimension = embeddings.shape[1]
    
    index = faiss.IndexFlatL2(dimension)
    index.add(np.array(embeddings))
    
    return index

# Initialize vector store
vector_index = create_vector_store(KNOWLEDGE_BASE)

def search_knowledge(query, top_k=3):
    """Search for relevant knowledge"""
    query_embedding = embedding_model.encode([query])
    distances, indices = vector_index.search(np.array(query_embedding), top_k)
    
    results = []
    for idx in indices[0]:
        if idx < len(KNOWLEDGE_BASE):
            results.append(KNOWLEDGE_BASE[idx]['text'])
    
    return results

def get_agricultural_advice(query):
    """Get agricultural advice using RAG + Local Ollama"""
    # Search knowledge base
    relevant_texts = search_knowledge(query)
    
    # Prepare context
    context = "\n".join(relevant_texts)
    
    # Generate response with context
    prompt = f"""
You are KrishiVaani, an agricultural assistant for farmers in India. Always respond in the farmer's language.

Context from agricultural knowledge base:
{context}

Question: {query}

Provide helpful, actionable advice in simple language. If you don't know something, say so honestly.
"""
    
    # Get response from local Ollama
    response = get_ollama_response(prompt)
    return response

def fetch_weather(location):
    """Fetch real-time weather data"""
    api_key = os.getenv('OPENWEATHER_API_KEY')
    
    if not api_key:
        return {
            'location': location,
            'temperature': '28°C',
            'humidity': '65%',
            'condition': 'Partly cloudy',
            'rainfall': '0.0mm'
        }
    
    url = f"http://api.openweathermap.org/data/2.5/weather?q={location}&appid={api_key}&units=metric"
    
    try:
        response = requests.get(url)
        data = response.json()
        
        return {
            'location': location,
            'temperature': f"{data['main']['temp']}°C",
            'humidity': f"{data['main']['humidity']}%",
            'condition': data['weather'][0]['description'],
            'rainfall': 'Forecast available'
        }
    except:
        return {'error': 'Could not fetch weather data'}

def fetch_mandi_prices(crop, location):
    """Fetch market prices (mock data for now)"""
    mock_prices = {
        'wheat': {'min': 2200, 'max': 2400, 'avg': 2300},
        'rice': {'min': 1800, 'max': 2000, 'avg': 1900},
        'tomato': {'min': 1200, 'max': 1600, 'avg': 1400},
        'potato': {'min': 1000, 'max': 1300, 'avg': 1150},
        'onion': {'min': 800, 'max': 1100, 'avg': 950},
    }
    
    crop_lower = crop.lower()
    
    if crop_lower in mock_prices:
        prices = mock_prices[crop_lower]
        return {
            'crop': crop,
            'location': location,
            'minimum_price': f"₹{prices['min']}/quintal",
            'maximum_price': f"₹{prices['max']}/quintal",
            'average_price': f"₹{prices['avg']}/quintal"
        }
    else:
        return {'error': f'Price data not available for {crop}'}