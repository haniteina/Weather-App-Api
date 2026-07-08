import requests

api_key = 'b826d765b29d9a0c8e23213b3d2a8d8f'

user_input = input("Enter city:")

weather_data = requests.get(
    f"https://api.openweathermap.org/data/2.5/weather?q={user_input}&units=metric&APPID={api_key}")

weather = weather_data.json()['weather'][0]['main']
temp = weather_data.json()['main']['temp']

print (f'The temperature in {user_input} is {temp}')
print(f'The weather in {user_input} is {weather}')