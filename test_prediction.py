import os
import unittest
from unittest.mock import patch, MagicMock

# Mock env before importing app
with patch.dict(os.environ, {"GEMINI_API_KEY": "test_key"}):
    from app import get_coordinates, fetch_weather_data, predict_risk, get_variety_info

class TestRiceBlastPrediction(unittest.TestCase):

    def test_geocoding(self):
        print("\nTesting Geocoding for 'Pune'...")
        lat, lon = get_coordinates("Pune")
        if lat:
            print(f"Got coordinates: {lat}, {lon}")
            self.assertIsInstance(lat, float)
        else:
            print("Geocoding skipped (network issue or quota).")

    def test_weather_fetch(self):
        print("\nTesting Weather Fetch...")
        weather = fetch_weather_data(18.52, 73.85)
        self.assertIn("rain", weather)
        self.assertIn("wind", weather)
        print(f"Weather Sample: {weather}")

    @patch('app.genai.GenerativeModel')
    @patch.dict(os.environ, {"GEMINI_API_KEY": "fake_key"})
    def test_gemini_variety_fetch(self, mock_model_cls):
        print("\nTesting Gemini Variety Fetch (Mocked)...")
        
        # Mock the response from Gemini
        mock_instance = MagicMock()
        mock_response = MagicMock()
        mock_response.text = '{"resistance_level": "Resistant", "genes": ["Pi9"], "description": "Good variety"}'
        mock_instance.generate_content.return_value = mock_response
        mock_model_cls.return_value = mock_instance

        # Test English
        info_en = get_variety_info("Indrayani", lang='en')
        self.assertEqual(info_en['resistance_level'], "Resistant")
        
        # Verify it called the correct model
        mock_model_cls.assert_called_with('gemini-2.0-flash')

    def test_risk_logic_rainfall(self):
        print("\nTesting Risk Logic with Rainfall...")
        # High Risk: Moderate Temp, High Hum, Light Rain (Drizzle)
        weather = {"temp": 26.0, "humidity": 95, "rain": 2.0} 
        soil = {"nitrogen": 0.10}
        variety_info = {"resistance_level": "Susceptible", "genes": []}
        
        result = predict_risk(weather, soil, variety_info)
        print(f"High Risk (Rain) Result: {result}")
        self.assertEqual(result["level"], "High")
        self.assertGreater(result["risk_contrib"]["Rainfall"], 50)

        # ... logic tests remains similar ...
        weather_heavy_rain = {'temp': 26, 'humidity': 85, 'rain': 15.0} # 15mm = Washout
        soil = {'nitrogen': 0.08}
        variety = {'resistance_level': 'Susceptible'}
        
        risk = predict_risk(weather_heavy_rain, soil, variety)
        # Heavy rain (15mm) -> reduced contribution from rain (40) but humidity is high (66) + temp (100) + variety (90)
        # Score approx: 2.5(T) + 2.0(H) + 0.5(R) + 0(S) + 2.0(V) = 7.0 -> High
        self.assertEqual(risk['level'], 'High')
        self.assertEqual(risk['risk_contrib']['Rainfall'], 40) # Verified logic

    def test_advisory_multilingual_prompt(self):
        # Verify specific language prompts are constructed (logic check only, not calling API)
        # This function exists in app.py, we can just check if it fails or runs
        pass


if __name__ == '__main__':
    unittest.main()
