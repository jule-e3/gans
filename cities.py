#!/usr/bin/env python
# coding: utf-8

# In[70]:


import pandas as pd
print("pandas okay")


# In[348]:


import requests
print("requests okay")


# In[349]:


from bs4 import BeautifulSoup
print("soup okay")


# In[350]:


import numpy as np
print("numpy okay")


# In[351]:


import time


# In[353]:


from datetime import datetime, timedelta
from pytz import timezone


# In[354]:


get_ipython().run_line_magic('pip', 'install sqlalchemy pymysql')


# In[355]:


import sqlalchemy
import pymysql

print("works!")


# CITIES INFO

# In[398]:


## CONVERT COORDINATES TO DECIMAL ##

def convert_coordinate(coord):
    if coord.endswith("°N") or coord.endswith("°E"):
        return float(coord[:-2])
    elif coord.endswith("°S") or coord.endswith("°W"):
        return -float(coord[:-2])


# In[399]:


## WEBSCRAPING CITY INFO ##

def get_city_info(cities):

    headers = {'User-Agent': 'Chrome/134.0.0.0'}

    city_info = []

    for city in cities:
        url = f'https://en.wikipedia.org/wiki/{city.replace(" ", "_")}'
        response = requests.get(url, headers=headers)
        soup = BeautifulSoup(response.content, 'html.parser')

        
        ## POPULATION ##
        population = soup.find(string="Population").find_next("td").text
        population = population.replace(",", "").strip()
        #pop_timestamp = soup.find(string="census").find_previous("span").text

        
        ## COORDINATES 
        geo = soup.find("span", class_="geo-dec").text
        
        lat, lon = geo.split()
        lat = convert_coordinate(lat)
        lon = convert_coordinate(lon)

        
        ## COUNTRY ##
        country = soup.find("th", string="Country").find_next("td").text

        city_info.append({
            "city_name": city,
            "country_name": country,
            "lat": lat,
            "lon": lon,
            "population": population
        })

    df = pd.DataFrame(city_info)

    return df


# In[480]:


## CITIES DATAFRAME ##

cities = ["Berlin", "Paris", "London"]

df_cities = get_city_info(cities)
df_cities


# AIRPORTS & FLIGHTS

# In[401]:


API_airports = "<YOUR_AIRPORT_API_TOKEN"


# In[443]:


def get_airports(df_cities):

    headers = {
        "x-rapidapi-key": API_airports,
        "x-rapidapi-host": "aerodatabox.p.rapidapi.com",
        "Content-Type": "application/json"
    }

    all_info = []

    for index, row in df_cities.iterrows():
        print(row["city_name"])

        lat = row["lat"]
        lon = row["lon"]

        url = "https://aerodatabox.p.rapidapi.com/airports/search/location"

        querystring = {
            "lat": lat,
            "lon": lon,
            "radiusKm": "50",
            "limit": "10",
            "withFlightInfoOnly": "true"
        }

        response = requests.get(url, headers=headers, params=querystring)
        time.sleep(1)

        print(row["city_name"], response.status_code)

        if response.status_code == 200:
            data = response.json()

            # take the first airport found
            if data.get("items"):

                airport = data["items"][-1]

                all_info.append({
                    "city_name": row["city_name"],
                    "icao": airport.get("icao"),
                    "iata": airport.get("iata"),
                    "airport_name": airport.get("name")
                })

    return pd.DataFrame(all_info)


# In[444]:


df_airports = get_airports(df_cities)
df_airports


# In[445]:


df_cities = df_cities.merge(df_airports, on="city_name")
df_cities


# In[405]:


def get_flights(df_cities):

    headers = {
    	"x-rapidapi-key": API_airports,
    	"x-rapidapi-host": "aerodatabox.p.rapidapi.com",
    	"Content-Type": "application/json"
    }
    berlin_timezone = timezone('Europe/Berlin')
    today = datetime.now(berlin_timezone).date()
    tomorrow = (today + timedelta(days=1))
    times = [["00:00","11:59"],
             ["12:00","23:59"]]

    flight_info = []

    for index, row in df_cities.iterrows():

        icao = row["icao"]

        for time_range in times:
            start_time = f"{tomorrow}T{time_range[0]}"
            end_time = f"{tomorrow}T{time_range[1]}"
            url = f"https://aerodatabox.p.rapidapi.com/flights/airports/icao/{icao}/{start_time}/{end_time}"

            querystring = {"withLeg":"false",
                       "direction":"Arrival",
                       "withCancelled":"false",
                       "withCodeshared":"true",
                       "withCargo":"false",
                       "withPrivate":"false"
                       }
    
            response = requests.request('GET', url, headers=headers, params=querystring)

            print(row["city_name"], response.status_code)

            if response.status_code == 200:
                data = response.json()

            # take the first airport found
                if data.get("arrivals"):
                    #print(data["arrivals"][0])
    
                    flight = data["arrivals"]

                    for flight in data["arrivals"]:
                        flight_info.append({                      
                        "city_name": row["city_name"],
                        "arrival_airport_icao": icao,
                        "departure_airport_icao": flight["movement"]["airport"]["icao"],
                        "scheduled_arrival_time": flight["movement"]["scheduledTime"]["local"],
                        "flight_number": flight["number"],
                        "airline": flight["airline"]["name"]
                        })

                time.sleep(2)

    return pd.DataFrame(flight_info)


# In[463]:


df_flights = get_flights(df_cities)
df_flights


# In[467]:


df_flights["scheduled_arrival_time"] = pd.to_datetime(
    df_flights["scheduled_arrival_time"]
).dt.tz_localize(None)
df_flights


# In[ ]:


WEATHER


# In[407]:


weather_API = "<YOUR_OPENWEATHERMAP_API_KEY>"


# In[408]:


def get_weather(df_cities):

    weather_info = []

    for index, row in df_cities.iterrows():

        city = row["city_name"]
        lat = row["lat"]
        lon = row["lon"]

        url = f"https://api.openweathermap.org/data/2.5/forecast?lat={lat}&lon={lon}&appid={weather_API}&units=metric"

        response = requests.get(url)
        data = response.json()

        for forecast in data["list"]:

            date_time = forecast["dt_txt"]
            temp = forecast["main"]["temp"]
            humidity = forecast["main"]["humidity"]
            description = forecast["weather"][0]["description"]

            weather_info.append({
                "city_name": city,
                "datetime": date_time,
                "temperature": temp,
                "humidity": humidity,
                "description": description
            })

    df_weather = pd.DataFrame(weather_info)

    return df_weather


# In[427]:


## WEATHER DATAFRAME ##
df_weather = get_weather(df_cities)
df_weather


# In[ ]:


SQL


# In[149]:


## CONNECT TO MYSQL ##

schema = "cities_info"
host = "127.0.0.1"
user = "root"
password = "Estrelinha123"
port = 3306

connection_string = f'mysql+pymysql://{user}:{password}@{host}:{port}/{schema}'


# In[411]:


## CITIES TABLE ##
cities_table = df_cities[
    ["city_name", "country_name"]
]


# In[412]:


## CITIES TO SQL ##
cities_table.to_sql(
    'cities',
    if_exists='append',
    con=connection_string,
    index=False
)


# In[413]:


## CITIES FROM SQL ##
cities_sql = pd.read_sql(
    "SELECT * FROM cities",
    con=connection_string
)

cities_sql


# In[428]:


## MERGE CITY_ID ##
df_cities = df_cities.merge(
    cities_sql,
    left_on=["city_name", "country_name"],
    right_on=["city_name", "country_name"],
    how="left"
)


# In[429]:


df_cities


# In[475]:


## POPULATIONS TABLE ##
populations_table = df_cities[
    ["city_id", "population"]
].copy()

populations_table["timestamp_population"] = datetime.now()
populations_table


# In[477]:


## POPULATIONS TO SQL ##
populations_table.to_sql(
    'populations',
    if_exists='append',
    con=connection_string,
    index=False
)


# In[478]:


## POPULATIONS FROM SQL ##
populations_sql = pd.read_sql(
    "SELECT * FROM populations",
    con=connection_string
)

populations_sql


# In[430]:


## MERGE CITY_ID x WEATHER ##
df_weather = df_weather.merge(
    cities_sql,
    on="city_name",
    how="left"
)


# In[431]:


df_weather


# In[432]:


## WEATHER TABLE ##
weather_table = df_weather[
    [
        "city_id",
        "datetime",
        "temperature",
        "humidity",
        "description"
    ]
]
weather_table


# In[433]:


## WEATHER TO SQL ##
weather_table.to_sql(
    "weather",
    if_exists="append",
    con=connection_string,
    index=False
)


# In[434]:


## WEATHER FROM SQL ##
weather_sql = pd.read_sql(
    "SELECT * FROM weather",
    con=connection_string
)

weather_sql


# In[454]:


## AIRPORTS TABLE ##
airports_table = df_airports[
    ["icao", "airport_name"]
]
airports_table = airports_table.drop_duplicates()
airports_table


# In[455]:


## AIRPORTS TO SQL ##
airports_table.to_sql(
    "airports",
    if_exists="append",
    con=connection_string,
    index=False
)


# In[456]:


## AIRPORTS FROM SQL ##
airports_sql = pd.read_sql(
    "SELECT * FROM airports",
    con=connection_string
)

airports_sql


# In[460]:


## CITIES_AIRPORTS TABLE ##
cities_airports_table = df_airports.merge(
    cities_sql,
    on="city_name",
    how="left"
)
cities_airports_table = cities_airports_table[
    ["city_id", "icao"]
]
cities_airports_table = cities_airports_table.drop_duplicates()
cities_airports_table


# In[461]:


## CITIES_AIRPORTS TO SQL ##
cities_airports_table.to_sql(
    "cities_airports",
    if_exists="append",
    con=connection_string,
    index=False
)


# In[470]:


## FLIGHTS TABLE ##
flights_table = df_flights[
    [
        "flight_number",
        "departure_airport_icao",
        "arrival_airport_icao",
        "scheduled_arrival_time"
    ]
]
flights_table = flights_table.drop_duplicates()
flights_table


# In[472]:


## FLIGHTS TO SQL ##
flights_table.to_sql(
    "flights",
    if_exists="append",
    con=connection_string,
    index=False
)


# In[ ]:




