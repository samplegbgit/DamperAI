from utils.loader import load_data
from analyzer import analyze_weather

data = load_data("../data/weather.csv")
analyze_weather(data)