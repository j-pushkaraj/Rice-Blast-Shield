# Rice Blast Shield

## Overview
Rice Blast Shield is an AI-powered agricultural tool designed to predict the risk of Rice Blast disease (*Magnaporthe oryzae*). It combines real-time weather data, soil analysis simulations, and genomic insights to provide farmers with actionable advisories.

## Features
- **Risk Prediction**: Calculates disease risk based on weather, soil conditions, and rice variety susceptibility.
- **Weather Integration**: Fetches real-time weather data (via Open-Meteo).
- **AI Analysis**: Uses Google Gemini AI to analyze rice varieties and soil conditions (with fallback simulations).
- **Multilingual Support**: Available in English, Hindi, Marathi, and Bengali.
- **Genomic Insights**: Provides information on resistance genes and origin of rice varieties.

## Setup

1. **Clone the repository**
2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```
3. **Environment Variables**
   Create a `.env` file with the following:
   ```
   SECRET_KEY=your_secret_key
   GEMINI_API_KEY=your_gemini_api_key
   ```
4. **Run the application**
   ```bash
   python app.py
   ```
   Access the app at `http://127.0.0.1:5000`.

## Notes
- An `*H` marker in the UI indicates that data was fetched from hardcoded/simulated sources due to API unavailability.
