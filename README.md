# 🌤️ DailySky - Weather App

**DailySky** is a simple and beautiful weather web application built with Django and Bootstrap. It allows users to input a city name and fetch real-time weather data using the OpenWeatherMap API.

---

## 🚀 Features

- Get current weather data for any city in the world
- Displays:
  - Country
  - Coordinates
  - Temperature (°C)
  - Pressure (hPa)
  - Humidity (%)
  - Weather description
- Handles errors gracefully (e.g., invalid city, no input)
- Responsive, clean, and modern UI with Bootstrap 5

---

## 🛠️ Tech Stack

- Python 3
- Django 4
- HTML5, CSS3, Bootstrap 5
- OpenWeatherMap API
- JavaScript (minimal)

---

## 🔧 Installation

### 1. Clone the repository
```bash
git clone https://github.com/yourusername/dailysky-weather-app.git
cd dailysky-weather-app
```

### 2. Create and activate a virtual environment
```bash
python -m venv env
source env/bin/activate  # On Windows use: env\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Set up your OpenWeatherMap API key
Replace the API key in views.py with your own key:
```python
api_key = "your_api_key_here"
```
You can get a free API key from: https://openweathermap.org/api

---

## 🧪 Running the App

```bash
python manage.py runserver
```
Visit http://127.0.0.1:8000 in your browser to use the app.

---

## 📁 Project Structure

```
dailysky/
├── templates/
│   └── dailysky/
│       └── index.html      # Main HTML template
├── views.py                # Weather logic and API integration
├── urls.py                 # App routing
├── static/                 # (Optional) Custom styles or images
└── ...
```

---

## 🙏 Credits

- OpenWeatherMap for the weather API
- Bootstrap for UI styling
- Django for the web framework

---

## 📄 License

This project is licensed under the MIT License.
