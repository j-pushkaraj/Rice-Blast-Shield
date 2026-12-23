<div align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=0:064e3b,50:16a34a,100:eab308&height=210&section=header&text=Rice%20Blast%20Shield&fontSize=42&fontColor=ffffff&fontAlignY=38&desc=AI%20Precision%20Disease%20Forecasting%20and%20Multilingual%20Agronomist&descAlignY=60&descSize=16&animation=fadeIn" width="100%" alt="Rice Blast Shield Banner" />
  <p>
    <img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=600&size=16&duration=3000&pause=1000&color=4ADE80&center=true&vCenter=true&width=760&height=34&lines=Precision+Rice+Blast+Forecasting+Across+250%2B+Indian+Varieties;Live+Open-Meteo+Telemetry+and+Regional+R-Gene+Profiling;Multilingual+Farmer+Advisories+in+EN%2C+HI%2C+MR+and+BN+via+Ollama" alt="Animated Highlights" />
  </p>


  <p>
    <img src="https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
    <img src="https://img.shields.io/badge/Flask-Web%20App-000000?style=for-the-badge&logo=flask&logoColor=white" alt="Flask" />
    <img src="https://img.shields.io/badge/Ollama-Llama%203.2-7C3AED?style=for-the-badge&logo=ollama&logoColor=white" alt="Ollama" />
    <img src="https://img.shields.io/badge/Open--Meteo-Live%20Weather-0EA5E9?style=for-the-badge&logo=icloud&logoColor=white" alt="Open-Meteo" />
    <img src="https://img.shields.io/badge/Chart.js-4.5-FF6384?style=for-the-badge&logo=chartdotjs&logoColor=white" alt="Chart.js" />
    <img src="https://img.shields.io/badge/Languages-EN%20%7C%20HI%20%7C%20MR%20%7C%20BN-16A34A?style=for-the-badge&logo=googletranslate&logoColor=white" alt="4 Languages" />
  </p>

  <p>
    <img src="https://img.shields.io/github/stars/j-pushkaraj/Rice-Blast-Shield?style=for-the-badge&color=f59e0b&labelColor=0f172a" alt="Stars" />
    <img src="https://img.shields.io/github/forks/j-pushkaraj/Rice-Blast-Shield?style=for-the-badge&color=10b981&labelColor=0f172a" alt="Forks" />
    <img src="https://img.shields.io/github/repo-size/j-pushkaraj/Rice-Blast-Shield?style=for-the-badge&color=16a34a&labelColor=0f172a" alt="Repo Size" />
    <img src="https://img.shields.io/github/last-commit/j-pushkaraj/Rice-Blast-Shield?style=for-the-badge&color=eab308&labelColor=0f172a" alt="Last Commit" />
  </p>

  <p>
    <a href="#-overview">Overview</a> •
    <a href="#-key-features">Features</a> •
    <a href="#-architecture">Architecture</a> •
    <a href="#-tech-stack">Tech Stack</a> •
    <a href="#-getting-started">Getting Started</a> •
    <a href="#-project-structure">Structure</a>
  </p>
</div>

<div align="center">
  <img src="https://raw.githubusercontent.com/j-pushkaraj/j-pushkaraj/main/assets/divider.svg?v=3" width="100%" alt="" />
</div>

## 🌾 Overview

**Rice Blast Shield** is a privacy-first AI precision agriculture platform that forecasts **Rice Blast disease** (*Magnaporthe oryzae*) outbreaks before crop damage occurs. By fusing real-time **Open-Meteo** weather telemetry, soil nitrogen profiles, a catalog of **250+ Indian rice varieties**, genomic resistance-gene profiling (`Pi-ta`, `Pi-b`, `Piz-t`, `Pi54`), and a locally hosted **Ollama (`llama3.2`)** AI agronomist, it delivers actionable advisories in **English, Hindi, Marathi, and Bengali**.

<div align="center">
  <img src="https://raw.githubusercontent.com/j-pushkaraj/j-pushkaraj/main/assets/divider.svg?v=3" width="100%" alt="" />
</div>

## ✨ Key Features

| Capability | Description |
| :--- | :--- |
| 🌦️ **Real-Time Weather & 10-Day Forecast** | Geocodes Indian villages/rice hubs and fetches live temperature, humidity, rainfall, and wind telemetry via **Open-Meteo** with **Chart.js** trend visualization. |
| 🧬 **250+ Indian Rice Varieties & R-Genes** | Maps regional varieties (Basmati, Indrayani, Sona Masuri, Gobindobhog, Ponni, Pokkali, Chakhao, etc.) to resistance levels, origins, and R-genes (`Pi-ta`, `Pi54`, `Piz-t`). |
| 🤖 **Local AI Agronomist (Ollama `llama3.2`)** | Generates structured JSON advisories, soil reports, and cultivar insights locally with persistent caching (`ollama_cache.json`) and zero API lock-in. |
| 🛡️ **Deterministic Agronomic Fallbacks** | Gracefully falls back to region-aware Indian agronomic heuristics (marked transparently) if the local LLM service is offline. |
| 🗣️ **4-Language Farmer Accessibility** | Full UI and advisory localization in **English (`en`)**, **Hindi (`hi`)**, **Marathi (`mr`)**, and **Bengali (`bn`)** via `/set_lang/<lang_code>`. |
| 📊 **Multi-Factor Risk Scoring Engine** | Weights temperature, humidity, drizzle vs. heavy-rain washout, soil nitrogen excess, and cultivar susceptibility into Low/Moderate/High risk alerts. |

<div align="center">
  <img src="https://raw.githubusercontent.com/j-pushkaraj/j-pushkaraj/main/assets/divider.svg?v=3" width="100%" alt="" />
</div>

## 🏗️ Architecture

```mermaid
flowchart TD
    Farmer["Farmer Web UI - EN, HI, MR, BN + Chart.js"] -->|POST Village and Rice Variety| Flask["Flask Server - app.py"]
    Flask -->|Geocode Location| Geo["Coordinate Lookup and Major Rice Hubs"]
    Geo --> Meteo["Open-Meteo Live Weather and 10-Day Forecast"]
    Flask -->|Cultivar Lookup| Varieties["250+ Indian Rice Varieties - varieties.py"]
    Flask -->|Soil, Genome and Advisory Prompts| Cache["Local Response Cache - ollama_cache.json"]
    Cache -->|Cache Miss| Ollama["Local Ollama LLM - llama3.2 on Port 11434"]
    Ollama -.->|Offline Fallback| Heuristics["Regional Indian Genomic and Soil Fallbacks"]
    Meteo --> Engine["Multi-Factor Rice Blast Risk Engine"]
    Varieties --> Engine
    Cache --> Engine
    Heuristics --> Engine
    Engine -->|Risk Level, R-Genes and Actionable Tips| Farmer

    style Farmer fill:#064e3b,stroke:#34d399,stroke-width:2px,color:#ffffff
    style Flask fill:#14532d,stroke:#22c55e,stroke-width:2px,color:#ffffff
    style Meteo fill:#0c4a6e,stroke:#38bdf8,stroke-width:2px,color:#ffffff
    style Ollama fill:#4c1d95,stroke:#a78bfa,stroke-width:2px,color:#ffffff
    style Engine fill:#713f12,stroke:#facc15,stroke-width:2px,color:#ffffff
```

<div align="center">
  <img src="https://raw.githubusercontent.com/j-pushkaraj/j-pushkaraj/main/assets/divider.svg?v=3" width="100%" alt="" />
</div>

## 🛠️ Tech Stack

| Layer | Technology | Role in Project |
| :--- | :--- | :--- |
| **Backend** | ![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white) ![Flask](https://img.shields.io/badge/Flask-000000?style=flat-square&logo=flask&logoColor=white) | Routing, multilingual session management, risk computation & caching |
| **Local AI** | ![Ollama](https://img.shields.io/badge/Ollama_llama3.2-7C3AED?style=flat-square&logo=ollama&logoColor=white) | On-device soil, genomic & multilingual agronomic advisory generation |
| **Weather API** | ![Open-Meteo](https://img.shields.io/badge/Open--Meteo-0EA5E9?style=flat-square&logo=icloud&logoColor=white) ![Requests](https://img.shields.io/badge/Requests-2563EB?style=flat-square&logo=python&logoColor=white) | Real-time meteorological & 10-day forecast ingestion |
| **Frontend** | ![HTML5](https://img.shields.io/badge/HTML5_Jinja2-E34F26?style=flat-square&logo=html5&logoColor=white) ![Chart.js](https://img.shields.io/badge/Chart.js_4.5-FF6384?style=flat-square&logo=chartdotjs&logoColor=white) | Interactive farmer dashboard & 10-day temperature/humidity chart |
| **Testing** | ![unittest](https://img.shields.io/badge/Python_unittest-16A34A?style=flat-square&logo=python&logoColor=white) | Geocoding, weather fetch & rainfall washout risk logic verification |

<div align="center">
  <img src="https://raw.githubusercontent.com/j-pushkaraj/j-pushkaraj/main/assets/divider.svg?v=3" width="100%" alt="" />
</div>

## 🚀 Getting Started

### Prerequisites
- Python **3.10+**
- [Ollama](https://ollama.com/) running locally with `llama3.2` *(optional — deterministic fallbacks work even without Ollama)*

### 1. Clone & Install Dependencies
```bash
git clone https://github.com/j-pushkaraj/Rice-Blast-Shield.git
cd Rice-Blast-Shield
python3 -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Configure Environment Variables
Create a `.env` file in the project root:
```env
SECRET_KEY=your_secret_key
OLLAMA_MODEL=llama3.2
```

### 3. Verify Local Ollama (Optional)
```bash
ollama pull llama3.2
python debug_models.py
```

### 4. Launch the Application
```bash
python app.py
```
Open **`http://127.0.0.1:5000`** in your browser and switch languages anytime between **English, हिंदी, मराठी, and বাংলা**.

<div align="center">
  <img src="https://raw.githubusercontent.com/j-pushkaraj/j-pushkaraj/main/assets/divider.svg?v=3" width="100%" alt="" />
</div>

## 📁 Project Structure

```text
Rice-Blast-Shield/
├── app.py                   # Flask server, i18n dictionary, weather/Ollama pipelines & risk engine
├── varieties.py             # Curated catalog of 250+ Indian rice varieties & major rice hubs
├── templates/
│   └── index.html           # Multilingual dashboard & Chart.js 10-day forecast visualizer
├── ollama_cache.json        # Cached AI soil, resistance & management advisories
├── debug_models.py          # Diagnostic CLI to verify local Ollama connectivity & models
├── test_prediction.py       # Unit tests for geocoding, weather & rainfall washout risk logic
├── requirements.txt         # Python dependencies (flask, requests, python-dotenv)
└── package.json             # Frontend Chart.js 4.5 dependency
```

<div align="center">
  <img src="https://raw.githubusercontent.com/j-pushkaraj/j-pushkaraj/main/assets/divider.svg?v=3" width="100%" alt="" />
</div>

<div align="center">
  <h3>👨‍💻 Author</h3>
  <p>Crafted with precision by <b>Pushkaraj Joshi</b></p>
  <a href="https://github.com/j-pushkaraj">
    <img src="https://img.shields.io/badge/GitHub-@j--pushkaraj-16A34A?style=for-the-badge&logo=github&logoColor=white" alt="GitHub Profile" />
  </a>
  <p><i>⭐ Star this repository if you found it useful!</i></p>
  <img src="https://capsule-render.vercel.app/api?type=waving&color=0:064e3b,50:16a34a,100:eab308&height=110&section=footer" width="100%" alt="Footer" />
</div>
