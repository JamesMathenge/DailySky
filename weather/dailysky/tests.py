# dailysky/tests.py

from django.test import TestCase, Client
from django.urls import reverse
from unittest.mock import patch

class WeatherAppTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.url = reverse('index')  # Make sure your URL name is 'index'

    def test_index_page_loads(self):
        """Test that the index page loads successfully with GET"""
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'dailysky/index.html')

    @patch('dailysky.views.requests.get')
    def test_valid_city_returns_weather_data(self, mock_get):
        """Test that a valid city returns weather data"""
        # Mock successful response from OpenWeatherMap API
        mock_get.return_value.status_code = 200
        mock_get.return_value.json.return_value = {
            'sys': {'country': 'KE'},
            'coord': {'lon': 36.8219, 'lat': -1.2921},
            'main': {'temp': 24.5, 'pressure': 1012, 'humidity': 60},
            'weather': [{'description': 'Clear Sky'}]
        }

        response = self.client.post(self.url, {'city': 'Nairobi'})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Nairobi')
        self.assertContains(response, '24.5°C')
        self.assertContains(response, 'Clear Sky')  # Fixed: removed .capitalize()

    def test_empty_city_returns_error(self):
        """Test that an empty city input returns an error message"""
        response = self.client.post(self.url, {'city': ''})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Please enter a city name.')

    @patch('dailysky.views.requests.get')
    def test_invalid_city_returns_error(self, mock_get):
        """Test that an invalid city returns a 'City not found' error"""
        mock_get.return_value.status_code = 404
        mock_get.return_value.json.return_value = {}

        response = self.client.post(self.url, {'city': 'InvalidCity123'})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'City not found. Please try again.')