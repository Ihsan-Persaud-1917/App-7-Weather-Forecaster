import requests as rq
import pandas as pd

def get_data(place, days, option, API_KEY, url):
    params = {
        'q': place,
        'appid': API_KEY,
        'units': 'metric'
    }
        
    response = rq.get(url, params=params)
    response.raise_for_status()
    
    data = response.json()
    
    x_data = []
    y_data = []
    
    forecast_days = data['list'][0:(days*8)]
    if option == 'Temperature':
        for day in forecast_days:
            x_data.append(pd.to_datetime(day['dt_txt']))
            y_data.append(day['main']['temp'])
            
    elif option == 'Sky':
        for day in forecast_days:
            x_data.append(pd.to_datetime(day['dt_txt']))
            y_data.append(f"https://openweathermap.org/payload/api/media/file/{day['weather'][0]['icon']}.png")
    
    return x_data, y_data