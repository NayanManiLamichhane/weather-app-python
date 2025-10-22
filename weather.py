import requests
api_key='bc14ce6f6ca6cee4f353c93fb231dc28'
user_input=input("Enter a city: ")

weather_data =requests.get(f"https://api.openweathermap.org/data/2.5/weather?q={user_input}&units=imperial&APPID={api_key}")

if(weather_data.status_code==200):
    long=weather_data.json()['coord']['lon']
    lati=weather_data.json()['coord']['lat']
    weather=weather_data.json()['weather'][0]['main']
    temp=round(weather_data.json()['main']['temp'])
    press=weather_data.json()['main']['pressure']

    print(f"COORDINATES IS {long},{lati}")
    print(f"WATHER IS {weather}")
    print(f"TEMPERATURE IS {temp}F")
    print(f"PRESSURE IS {press}mm of hg")

else:
    print("ERROR HAPPEND")