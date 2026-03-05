from flask import Flask, render_template, request, jsonify, session, redirect, url_for
import requests
import datetime
import os
import json

from dotenv import load_dotenv
from varieties import RICE_VARIETIES_LIST, MAJOR_RICE_HUBS

# Load env variables
load_dotenv()

app = Flask(__name__)
# Secret key for session
app.secret_key = os.getenv("SECRET_KEY", "super-secret-farmer-key")

# Ollama Setup
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3.2")
OLLAMA_API_URL = "http://localhost:11434/api/generate"

print(f"✅ Configured to use Local Llama Model: {OLLAMA_MODEL}")

# Multilingual Dictionary
TRANSLATIONS = {
    'en': {
        'title': 'Rice Blast Shield',
        'subtitle': 'Precision Disease Forecasting & AI Agronomist',
        'field_params': 'Field Parameters',
        'location': 'Village / Location',
        'variety': 'Rice Variety',
        'analyze_btn': 'Analyze Risk',
        'risk_assessment': 'Risk Assessment',
        'risk_for': 'For',
        'generated_at': 'Analysis generated at',
        'farmer_advisory': 'Farmer Advisory',
        'weather': 'Live Weather',
        'temp': 'Temp',
        'humidity': 'Humidity',
        'rain': 'Rainfall',
        'wind': 'Wind',
        'crop_health': 'Crop Health',
        'soil_n': 'Soil Nitrogen',
        'high_risk_n': 'High Level (Risky)',
        'optimal_n': 'Optimal Level',
        'ready_msg': 'Ready to Analyze',
        'enter_msg': 'Enter your location and rice variety to check for Rice Blast risk instantly.',
        'safe_process': 'Secure & Private Analysis',
        'analyzing': 'Analyzing Field Data...',
        'genomic_analysis': 'Genomic Analysis',
        'r_genes': 'Resistance Genes',
        'origin': 'Origin',
        'traits': 'Key Traits',
        'report_title': 'Soil & Agronomy Report',
        'soil_type': 'Soil Texture',
        'ph_level': 'pH Level'
    },
    'hi': {
        'title': 'धान सुरक्षा कवच',
        'subtitle': 'सटीक रोग पूर्वानुमान और एआई कृषि विशेषज्ञ',
        'field_params': 'खेत का विवरण',
        'location': 'गाँव / स्थान',
        'variety': 'धान की किस्म',
        'analyze_btn': 'जोखिम जांचें',
        'risk_assessment': 'जोखिम मूल्यांकन',
        'risk_for': 'के लिए',
        'generated_at': 'रिपोर्ट का समय',
        'farmer_advisory': 'किसान सलाह',
        'weather': 'मौसम का हाल',
        'temp': 'तापमान',
        'humidity': 'नमी',
        'rain': 'वर्षा',
        'wind': 'हवा',
        'crop_health': 'फसल स्वास्थ्य',
        'soil_n': 'मिट्टी में नाइट्रोजन',
        'high_risk_n': 'उच्च स्तर (जोखिम)',
        'optimal_n': 'इष्टतम स्तर',
        'ready_msg': 'विश्लेषण के लिए तैयार',
        'enter_msg': 'ब्लास्ट रोग के जोखिम की जांच के लिए अपना गाँव और किस्म दर्ज करें।',
        'safe_process': 'सुरक्षित और निजी विश्लेषण',
        'analyzing': 'खेत के डेटा का विश्लेषण हो रहा है...',
        'genomic_analysis': 'जीनोम विश्लेषण',
        'r_genes': 'प्रतिरोध जीन (R-Genes)',
        'origin': 'उत्पत्ति',
        'traits': 'विशेषताएँ',
        'report_title': 'मृदा और कृषि रिपोर्ट',
        'soil_type': 'मिट्टी का प्रकार',
        'ph_level': 'pH स्तर'
    },
    'mr': {
        'title': 'धान सुरक्षा कवच',
        'subtitle': 'अचूक रोग अंदाज आणि एआय कृषी तज्ञ',
        'field_params': 'शेताचा तपशील',
        'location': 'गाव / ठिकाण',
        'variety': 'तांदळाची जात (वाण)',
        'analyze_btn': 'धोका तपासा',
        'risk_assessment': 'धोका जोखीम',
        'risk_for': 'साठी',
        'generated_at': 'अहवाल वेळ',
        'farmer_advisory': 'शेतकरी सल्ला',
        'weather': 'हवामान स्थिती',
        'temp': 'तापमान',
        'humidity': 'आद्रता',
        'rain': 'पाऊस',
        'wind': 'वारा',
        'crop_health': 'पीक आरोग्य',
        'soil_n': 'मातीतील नायट्रोजन',
        'high_risk_n': 'जास्त पातळी (धोकादायक)',
        'optimal_n': 'योग्य पातळी',
        'ready_msg': 'विश्लेषण करण्यास तयार',
        'enter_msg': 'ब्लास्ट रोगाचा धोका तपासण्यासाठी आपले गाव आणि जात प्रविष्ट करा.',
        'safe_process': 'सुरक्षित आणि खाजगी विश्लेषण',
        'analyzing': 'डेटाचे विश्लेषण करत आहे...',
        'genomic_analysis': 'जीनोम विश्लेषण',
        'r_genes': 'प्रतिकार जीन (R-Genes)',
        'origin': 'मूळ',
        'traits': 'महत्त्वाची वैशिष्ट्ये',
        'report_title': 'मृदा आणि कृषी अहवाल',
        'soil_type': 'मातीचा प्रकार',
        'ph_level': 'pH पातळी'
    },
    'bn': {
        'title': 'ধান ুরক্ষা কবচ',
        'subtitle': 'নির্ভুল রোগ পূর্বাভাস এবং এআই কৃষি বিশেষজ্ঞ',
        'field_params': 'ক্ষেতের বিবরণ',
        'location': 'গ্রাম / স্থান',
        'variety': 'ধানের জাত',
        'analyze_btn': 'ঝুঁকি বিশ্লেষণ করুন',
        'risk_assessment': 'ঝুঁকি মূল্যায়ন',
        'risk_for': 'জন্য',
        'generated_at': 'রিপোর্ট তৈরির সময়',
        'farmer_advisory': 'কৃষক পরামর্শ',
        'weather': 'বর্তমান আবহাওয়া',
        'temp': 'তাপমাত্রা',
        'humidity': 'আর্দ্রতা',
        'rain': 'বৃষ্টিপাত',
        'wind': 'বাতাস',
        'crop_health': 'ফসলের স্বাস্থ্য',
        'soil_n': 'মাটিতে নাইট্রোজেন',
        'high_risk_n': 'উচ্চ মাত্রা (ঝুঁকিপূর্ণ)',
        'optimal_n': 'সঠিক মাত্রা',
        'ready_msg': 'বিশ্লেষণের জন্য প্রস্তুত',
        'enter_msg': 'ব্লাস্ট রোগের ঝুঁকি পরীক্ষা করতে আপনার গ্রাম এবং ধানের জাত লিখুন।',
        'safe_process': 'নিরাপদ এবং ব্যক্তিগত বিশ্লেষণ',
        'analyzing': 'ডেটা বিশ্লেষণ করা হচ্ছে...',
        'genomic_analysis': 'জিনোম বিশ্লেষণ',
        'r_genes': 'প্রतिकार जीन (R-Genes)',
        'origin': 'উত্পত্তি',
        'genomic_analysis': 'জিনোম বিশ্লেষণ',
        'r_genes': 'প্রতিরোধ জিন (R-Genes)',
        'origin': 'উত্পত্তি',
        'traits': 'মূল বৈশিষ্ট্য',
        'report_title': 'মাটি ও কৃষি প্রতিবেদন',
        'soil_type': 'মাটির ধরন',
        'ph_level': 'পিএইচ মাত্রা'
    }
}

from functools import lru_cache
import random
import time

import hashlib
import json

# --- Persistent Caching Setup ---
CACHE_FILE = "ollama_cache.json"

def load_cache():
    if os.path.exists(CACHE_FILE):
        try:
            with open(CACHE_FILE, "r") as f:
                return json.load(f)
        except:
            return {}
    return {}

def save_cache(cache_data):
    try:
        with open(CACHE_FILE, "w") as f:
            json.dump(cache_data, f, indent=2)
    except Exception as e:
        print(f"⚠️ Cache Save Failed: {e}")

# Load cache on startup
API_CACHE = load_cache()
print(f"📦 Loaded {len(API_CACHE)} cached API responses.")

class CachedResponse:
    def __init__(self, text):
        self.text = text

# Global lock for API configuration safety
from threading import Lock
API_LOCK = Lock()

def call_ollama_api(prompt, model=OLLAMA_MODEL, retries=3):
    """Calls local Ollama API with persistent caching."""
    
    # 1. Check Output Cache (Persistent)
    prompt_hash = hashlib.md5(prompt.encode('utf-8')).hexdigest()
    
    if prompt_hash in API_CACHE:
        print(f"⚡ Cache Hit ({prompt_hash[:8]}). Skipping API call.")
        return CachedResponse(API_CACHE[prompt_hash])

    payload = {
        "model": model,
        "prompt": prompt,
        "stream": False,
        "format": "json" # Request JSON output
    }

    for attempt in range(retries):
        try:
            response = requests.post(OLLAMA_API_URL, json=payload, timeout=60)
            response.raise_for_status()
            result_json = response.json()
            generated_text = result_json.get("response", "")
            
            # 2. Save to Cache on Success
            if generated_text:
                API_CACHE[prompt_hash] = generated_text
                save_cache(API_CACHE)
                
            return CachedResponse(generated_text)
        except requests.exceptions.RequestException as e:
             # Basic retry logic
             wait_time = (2 ** attempt) + random.random()
             print(f"⚠️ Ollama Connection Failed. Retrying in {wait_time:.2f}s... (Attempt {attempt+1}/{retries})")
             time.sleep(wait_time)
        except Exception as e:
             print(f"⚠️ Ollama Error: {e}")
             break
             
    raise Exception("Max retries exceeded for Ollama API")

# --- 1. Weather API Integration (Open-Meteo) ---
def get_coordinates(city_name):
    try:
        url = "https://nominatim.openstreetmap.org/search"
        params = {'q': city_name, 'format': 'json', 'limit': 1}
        headers = {'User-Agent': 'RiceBlastApp/1.0'}
        r = requests.get(url, params=params, headers=headers, timeout=5)
        data = r.json()
        if data:
            return float(data[0]['lat']), float(data[0]['lon'])
    except Exception as e:
        print(f"Geocoding Error: {e}")
    return None, None

def fetch_weather_data(lat, lon):
    try:
        url = "https://api.open-meteo.com/v1/forecast"
        params = {
            "latitude": lat,
            "longitude": lon,
            "current": ["temperature_2m", "relative_humidity_2m", "precipitation", "wind_speed_10m", "weather_code"],
            "daily": ["temperature_2m_max", "temperature_2m_min", "relative_humidity_2m_mean", "precipitation_sum", "wind_speed_10m_max"],
            "timezone": "auto"
        }
        r = requests.get(url, params=params, timeout=5)
        data = r.json()
        
        if "error" in data:
            print(f"DEBUG: Open-Meteo Error: {data}")
            return {"temp": 28, "humidity": 75, "rain": 0, "wind": 5, "daily": {}, "desc": "API Error"}

        current = data.get("current", {})
        daily = data.get("daily", {})
        
        weather = {
            "temp": current.get("temperature_2m", 25),
            "humidity": current.get("relative_humidity_2m", 80),
            "rain": current.get("precipitation", 0),
            "wind": current.get("wind_speed_10m", 0),
            "daily": daily,
            "desc": "Sunny" if current.get("precipitation", 0) == 0 else "Rainy",
            "source": "API"
        }
        return weather
    except Exception as e:
        print(f"Weather Fetch Error: {e}")
        return {"temp": 28, "humidity": 75, "rain": 0, "wind": 5, "daily": {}, "desc": "Unknown", "source": "Hardcoded"}

# --- 2. Advanced Heuristic Logic ("The Mangaporthe Algorithm") ---
def predict_risk(weather, soil, variety_info):
    # This logic aims to model the actual epidemiology of Magnaporthe oryzae
    score = 0
    contrib = {}
    
    # FACTORS
    temp = weather['temp']
    hum = weather['humidity']
    rain = weather.get('rain', 0)
    
    # 1. Temperature Window (Fungal sporulation requires 25-28C)
    if 25 <= temp <= 28:
        score += 25
        contrib['Temperature'] = 100
    elif 20 <= temp <= 32:
        score += 15
        contrib['Temperature'] = 60
    else:
        contrib['Temperature'] = 10

    # 2. Humidity / Leaf Wetness (CRITICAL for Spore Germination)
    # Spores need >89% humidity or leaf wetness for 9+ hours
    if hum >= 90:
        score += 35   # Major weight
        contrib['Humidity'] = 100
    elif hum >= 80:
        score += 20
        contrib['Humidity'] = 60
    else:
        contrib['Humidity'] = 10
        
    # 3. Rainfall Interaction
    # Drizzle spreads spores (bad). Heavy rain washes them off (good).
    if 0.1 <= rain <= 5.0: # Drizzle / Mist -> Enhances Leaf Wetness
        score += 15
        contrib['Rainfall'] = 100 
    elif rain > 10.0: # Washout effect
        score -= 10 
        contrib['Rainfall'] = -20 # Negative risk
    else:
        contrib['Rainfall'] = 0

    # 4. Host Susceptibility & Soil Synergy
    # Epidemiological Fact: High Nitrogen makes the plant softer and riskier.
    # If Variety is Susceptible AND Nitrogen is High, risk EXPLODES.
    
    n_level = float(soil.get('nitrogen', 0.08))
    res_level = variety_info.get("resistance_level", "Susceptible")
    
    variety_score = 0
    if "Susceptible" in res_level:
        variety_score = 25
        contrib['Variety'] = 100
    elif "Moderate" in res_level:
        variety_score = 10
        contrib['Variety'] = 40
    
    # Synergy Multiplier for Nitrogen
    if n_level > 0.09: # High Nitrogen
        if "Susceptible" in res_level:
            # SYNERGY: Susceptible + High N = 1.5x Multiplier
            variety_score *= 1.5 
            score += 10 # Extra penalty
        else:
            variety_score += 5 # Just bad soil
        contrib['Soil'] = 100
    else:
        contrib['Soil'] = 10
        
    score += variety_score

    # Normalize Score to 0-10
    # Max possible ~ 25(T) + 35(H) + 15(R) + 37.5(V+N) = ~112
    final_score = min(score / 10, 10.0)

    # Classification
    risk_level = "Low"
    if final_score >= 7.0: risk_level = "High"
    elif final_score >= 4.0: risk_level = "Medium"

    return {
        "score": round(final_score, 1),
        "level": risk_level,
        "risk_contrib": contrib
    }

@lru_cache(maxsize=128)
def get_variety_info(variety, lang='en'):
    # Simple hash-based fallback if API fails
    input_hash = sum(ord(c) for c in variety)
    fallback_res = "Susceptible" if input_hash % 2 == 0 else "Moderate"
    
    prompt = f"""
    Rice variety '{variety}' blast resistance?
    Return JSON ONLY: {{ "resistance_level": "Resistant" or "Susceptible" or "Moderate" }}
    If unknown, assume Susceptible.
    """
    try:
        response = call_ollama_api(prompt)
        text = response.text.strip()
        data = json.loads(text)
        data["source"] = "API"
        return data
    except Exception as e:
        print(f"⚠️ Ollama Variety Fetch Failed: {e}")
        return {"resistance_level": fallback_res, "genes": [], "description": "Data unavailable (Offline Mode).", "source": "Hardcoded"}

@lru_cache(maxsize=128)
def get_soil_info(location):
    # Default/Fallback structure
    # Rice needs slightly acidic soil (pH 5.5 - 6.5)
    # N: High > 0.1% | P: > 0.05% | K: > 0.08%
    
    # Deterministic fallback based on city name hash for consistency
    h = sum(ord(c) for c in location)
    
    # Accurate fallback simulation logic
    sim_n = 0.07 + (h % 5) * 0.01  # 0.07 - 0.11
    sim_p = 0.03 + (h % 4) * 0.01  # 0.03 - 0.06
    sim_k = 0.05 + (h % 6) * 0.01  # 0.05 - 0.10
    sim_ph = 5.5 + (h % 20) * 0.1  # 5.5 - 7.5
    
    types = ["Clay Loam", "Silt Loam", "Sandy Loam", "Alluvial Soil", "Black Cotton Soil"]
    sim_type = types[h % len(types)]

    offline_data = {
        "nitrogen": round(sim_n, 3), 
        "phosphorus": round(sim_p, 3), 
        "potassium": round(sim_k, 3),
        "ph": round(sim_ph, 1),
        "type": sim_type,
        "source": "Hardcoded"
    }

    prompt = f"""
    Soil params {location}, India. JSON ONLY:
    {{ "nitrogen": float(0-1), "phosphorus": float, "potassium": float, "ph": float, "type": "str" }}
    """
    try:
        response = call_ollama_api(prompt)
        text = response.text.strip()
        data = json.loads(text)
        
        # Merge with offline_data defaults to ensure no missing keys
        merged_data = offline_data.copy()
        merged_data.update(data)
        
        # Ensure 'ph' key is lower case if different
        if "pH" in merged_data: merged_data["ph"] = merged_data.pop("pH")
        
        merged_data["source"] = "API"
        return merged_data
    except Exception as e:
        print(f"⚠️ Ollama Soil Fetch Failed: {e}")
        return offline_data

@lru_cache(maxsize=128)
def get_genome_analysis(variety, lang='en'):
    prompt = f"""
    Act as an agricultural expert. Analyze the rice variety '{variety}'. 
    Provide real scientific or agronomic data. Do NOT use placeholders.
    
    Return a valid JSON object with this exact structure:
    {{ 
        "genes": ["Pi-ta", "Piz-t"], 
        "origin": "Thanjavur, Tamil Nadu", 
        "traits": ["Drought resistant", "Short grain", "High yield"] 
    }}
    
    Replace the example values with actual data for '{variety}'.
    Lang: {lang}.
    """
    try:
        response = call_ollama_api(prompt)
        text = response.text.strip()
        data = json.loads(text)
        data["source"] = "API"
        return data
    except Exception as e:
        print(f"Genome Error: {e}")
        # Robust Deterministic Fallback (Simulation Mode)
        # 1. Check Local Knowledge Base for Popular Varieties (ACCURACY UPGRADE)
        KNOWN_VARIETIES = {
            "ambe mohar": {
                "origin": "Maval/Mulshi, Maharashtra",
                "genes": ["Pi-b", "Piz-t"], 
                "traits": ["Aromatic Scent (Mango)", "Short Grain", "Drought Susceptible"]
            },
            "basmati": {
                "origin": "India/Pakistan (Himalayan)",
                "genes": ["Pi54", "Pi-kh"], 
                "traits": ["Extra Long Grain", "Aromatic", "Cooks Fluffy"]
            },
            "indrayani": {
                "origin": "Maharashtra, India",
                "genes": ["Pi-ta"], 
                "traits": ["Sticky Texture", "Medium Grain", "High Yield"]
            },
            "sona masoori": {
                "origin": "Andhra Pradesh, India",
                "genes": ["Pi2", "Pi-z"], 
                "traits": ["Lightweight", "Low Starch", "Medium Grain"]
            },
            "ir 64": {
                "origin": "IRRI, Philippines",
                "genes": ["Pi-ta", "Pi-b", "Pi-kh"], 
                "traits": ["Semi-dwarf", "High Resistance", "High Yield"]
            }
        }
        
        v_lower = variety.lower()
        for k, v in KNOWN_VARIETIES.items():
            if k in v_lower:
                v["source"] = "Hardcoded"
                return v

        # 2. If unknown, use Hash-Based Simulation with INDIAN CONTEXT
        random.seed(variety) # Seed with variety name for consistency
        
        # Heuristic Region Mapping (Accuracy Upgrade)
        v_low = variety.lower()
        
        # North India
        if any(x in v_low for x in ["basmati", "pusa", "sharbat", "sugandha", "pant"]):
             origins = ["Karnal, Haryana", "Dehradun, Uttarakhand", "Amritsar, Punjab", "Tarai Region, UP"]
        
        # South India (TN/Karnataka/AP)
        elif any(x in v_low for x in ["ponni", "samba", "kavuni", "karuppu", "sona", "masoori", "mtu", "bpt"]):
             origins = ["Thanjavur, Tamil Nadu", "Kaveri Delta, TN", "Mandya, Karnataka", "East Godavari, AP"]
        
        # Kerala (Red Rice)
        elif any(x in v_low for x in ["matta", "navara", "njavara", "kaima", "jeeraka"]):
             origins = ["Palakkad, Kerala", "Wayanad, Kerala", "Kuttanad, Kerala"]
             
        # West Bengal / East India
        elif any(x in v_low for x in ["gobindo", "govind", "tulai", "kataribhog", "badshabhog", "radha"]):
             origins = ["Bardhaman, West Bengal", "Dinajpur, West Bengal", "Hooghly, West Bengal"]
             
        # North East (Assam/Manipur)
        elif any(x in v_low for x in ["joha", "bora", "chakhao", "black rice", "manipuri"]):
             origins = ["Brahmaputra Valley, Assam", "Imphal, Manipur", "Guwahati, Assam"]
             
        # Maharashtra / Gujarat
        elif any(x in v_low for x in ["kolam", "wada", "ambe", "indrayani", "surti", "ghansal"]):
             origins = ["Palghar, Maharashtra", "Maval, Pune", "Raigad, Konkan", "Nashik, Maharashtra"]
             
        # Central/East India (Chattisgarh/Odisha)
        elif any(x in v_low for x in ["swarna", "mtu 1010", "ir 64", "ir 36", "hmt", "pooja", "vishnu"]):
             origins = ["Raipur, Chhattisgarh", "Sambalpur, Odisha", "Cuttack, Odisha"]
             
        else:
             # Intelligent Default based on name sound
             if "samba" in v_low or "shali" in v_low:
                 origins = ["Tamil Nadu", "Kerala"]
             elif "bhog" in v_low:
                 origins = ["West Bengal", "Odisha"]
             elif "shala" in v_low:
                 origins = ["Kerala", "Karnataka"]
             else:
                 origins = [
                     "Gangetic Plains, West Bengal", "Godavari Delta, AP", 
                     "Punjab Plains", "Kaveri Basin, TN",
                     "Mahanadi Basin, Chhattisgarh"
                 ]

        r_genes = ["Pi-ta", "Pi-b", "Piz-t", "Pi54", "Pi1", "Pi2", "Pi33", "Pi-km", "Pi-z"]
        traits_pool = [
            "Drought Tolerance", "High Yield Potential", "Early Maturity", 
            "Aromatic Grain", "Blast Resistance", "Submergence Tolerance",
            "Fine Grain Quality", "Salt Tolerance"
        ]
        
        sim_origin = random.choice(origins)
        sim_genes = random.sample(r_genes, k=random.randint(2, 4))
        sim_traits = random.sample(traits_pool, k=3)
        
        return {
            "genes": sim_genes, 
            "origin": sim_origin, 
            "traits": sim_traits,
            "source": "Hardcoded"
        }

def get_advisory(risk_level, variety, weather, lang='en'):
    prompts = {
        'en': f"Provide 3 specific, actionable agricultural advice tips for Rice Blast management ({risk_level} Risk) for variety '{variety}'. Weather: {weather['temp']}C. Return ONLY a JSON list of strings, e.g. [\"Spray Tricyclazole\", \"Reduce Nitrogen\", \"Monitor water level\"].",
        'hi': f"चावल के ब्लास्ट रोग ({risk_level} जोखिम) के लिए 3 विशिष्ट सलाह दीजिए। केवल JSON सूची लौटाएं।",
        'mr': f"भाताच्या ब्लास्ट रोगासाठी ({risk_level} धोका) ३ विशिष्ट सल्ले द्या. फक्त JSON यादी परत करा.",
        'bn': f"ধানের ব্লাস্ট রোগের ({risk_level} ঝুঁকি) জন্য ৩টি নির্দিষ্ট পরামর্শ দিন। শুধুমাত্র JSON তালিকা ফেরত দিন।"
    }
    
    try:
        # Reducing tokens/cost by kepting it very brief
        response = call_ollama_api(prompts.get(lang, prompts['en']))
        text = response.text.strip()
        return {"items": json.loads(text), "source": "API"}
    except Exception as e:
        print(f"Advisory Error: {e}")
        # Deterministic fallback advisory
        base_alerts = [
            "Monitor Leaf Health: Check for diamond-shaped lesions on leaves daily.",
            "Fertilizer Control: Strictly avoid Urea/Nitrogen application during cloudy weather.",
            "Water Management: Maintain constant water depth of 5-7cm to reduce pathogen spread."
        ]
        if risk_level == "High":
             base_alerts = [
                 "⚠️ CRITICAL ACTION: Spray Tricyclazole 75 WP (0.6g/L) or Isoprothiolane immediately.",
                 "STOP Nitrogen Fertilizers: Excess nitrogen will accelerate the fungal spread rapidly.",
                 "Foliar Spray: Apply Edifenphos 50 EC (1ml/L) if lesions are visible on panicles."
             ]
        return {"items": base_alerts, "source": "Hardcoded"}


# --- Routes ---
@app.route('/set_lang/<lang_code>')
def set_language(lang_code):
    if lang_code in TRANSLATIONS:
        session['lang'] = lang_code
    return redirect(request.referrer or url_for('index'))

@app.route('/', methods=['GET', 'POST'])
def index():
    result = None
    # Default lang English
    lang = session.get('lang', 'en')
    t = TRANSLATIONS[lang]

    if request.method == 'POST':
        village = request.form.get('village')
        variety = request.form.get('variety')
        
        try:
            # 1. Geo & Weather
            lat, lon = get_coordinates(village)
            if not lat:
                raise ValueError(f"Location '{village}' not found.")
            
            weather = fetch_weather_data(lat, lon)
            
            # 2. AI Fetch
            soil = get_soil_info(village)
            susceptibility = get_variety_info(variety, lang)
            genome = get_genome_analysis(variety, lang)
            
            # 3. Predict
            risk = predict_risk(weather, soil, susceptibility)
            
            # 4. Advisory
            advisory = get_advisory(risk['level'], variety, weather, lang)

            # 5. Forecast Graph Data
            dates = weather['daily'].get('time', [])[:10]
            temps = weather['daily'].get('temperature_2m_max', [])[:10]
            hums = weather['daily'].get('relative_humidity_2m_mean', [])[:10]
            forecast = [{"date": d, "temp": t, "humidity": h} for d,t,h in zip(dates, temps, hums)]

            result = {
                "village": village,
                "variety": variety,
                "weather": weather,
                "soil": soil,
                "susceptibility": susceptibility,
                "genome": genome,
                "risk": risk,
                "advisory": advisory,
                "forecast": forecast,
                "generated_at": datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
            }

        except Exception as e:
            result = {"error": str(e)}

    return render_template('index.html', result=result, t=t, current_lang=lang, 
                         varieties=sorted(RICE_VARIETIES_LIST), locations=sorted(MAJOR_RICE_HUBS))


if __name__ == '__main__':
    app.run(debug=True)
