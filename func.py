import json
import requests
import pandas as pd
import time

API_KEY = '' #mettre votre clef api openweather ici

# On utilise l'api d'openweather pour avoir la lat et la long de chaque ville

def get_city_name(city_name:str, api_key=API_KEY):
    base_url = "http://api.openweathermap.org/geo/1.0/direct?q="
    complete_url = f"{base_url}{city_name}&limit=1&appid={api_key}"
    response = requests.get(complete_url)
    return response.json()

print(get_city_name('Paris'))

def get_city_geoloc(city_name):
    geoloc_data = get_city_name(city_name)
    if geoloc_data:
        lat = geoloc_data[0]['lat']
        lon = geoloc_data[0]['lon']
        return [city_name, lat, lon]
    else:
        return [city_name, None, None]

def get_cities_geoloc(cities):
    cities_geoloc = []
    for city in cities:
        geoloc = get_city_geoloc(city)
        cities_geoloc.append(geoloc)
        time.sleep(1) 
    return cities_geoloc

def get_weather_forecast(lat, lon, api_key=API_KEY):
    base_url = "https://api.openweathermap.org/data/2.5/forecast/daily?"
    complete_url = f"{base_url}lat={lat}&lon={lon}&cnt=7&appid={api_key}"
    print(complete_url)
    response = requests.get(complete_url)
    return response.json()

def get_weathers_for_cities(cities_geoloc):
    cities_weather = []
    for city, lat, lon in cities_geoloc:
        if lat is not None and lon is not None:
            weather_data = get_weather_forecast(lat, lon)
            cities_weather.append((city, weather_data))
            time.sleep(1) 
    return cities_weather

def export_to_csv(data, filename):
    df = pd.DataFrame(data)
    df.to_csv(filename, index=False)

#Données de test

def import_json_to_dict(filename):
    with open(filename, 'r', encoding='utf-8') as file:
        data = json.load(file)
    return data

def import_jsons(jsons):
    data = []
    for json_file in jsons:
            data.append(import_json_to_dict(json_file))
    return data

jsons = ['paris.json', 'lyon.json', 'marseille.json']
data = import_jsons(jsons) 
# print(data)

def ranking_by_weather(cities_weather):
    ranking = []
    for city, weather_data in cities_weather:
        if 'list' in weather_data:
            total_score = sum(day['weather'][0]['id'] for day in weather_data['list'])
            average_score = total_score / len(weather_data['list'])
            ranking.append((city, average_score))
    ranking.sort(key=lambda x: x[1])
    return ranking

# print(ranking_by_weather(data))

# print(get_city_geoloc('Paris'))
# print(get_weather_forecast(get_city_geoloc('Paris')[1], get_city_geoloc('Paris')[2]))
# export_to_csv(cities_geoloc, 'cities_geoloc.csv')

 # recuperer les prevision pour les 7 prochain jour et calculer la moyenne du weather score
# def ranking_by_weather(cities_weather):
#     ranking = []
#     for city, weather_data in cities_weather:
#         if 'list' in weather_data:
#             total_score = sum(day['weather'][0]['id'] for day in weather_data['list'])
#             average_score = total_score / len(weather_data['list'])
#             ranking.append((city, average_score))
#     ranking.sort(key=lambda x: x[1])
#     return ranking

# def get_moyenne_7jour(city_weather):
#     moyenne = 0
#     for i in [0;7]:
#         moyenne  += city_weather[i]
#     return moyenne
    
#   #faire un classemnt des ville avec le meilleur score
# def ranking(moyenne) :
#     for citie in all_cities:
#       if 
#     


# tracer la carte des villes avec le meilleur score
# Pour les 5 meilleures villes, scrape 5 hôtels 