import requests

API_KEY = "fcb9d9ecd7582128d5dab13e7c3559fe"

while True:
    print("\n========== WEATHER APP ==========")
    city = input("Enter city name (or type 'exit' to quit): ")

    if city.lower() == "exit":
        print("Thank you for using the Weather App!")
        break

    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

    try:
        response = requests.get(url)
        data = response.json()

        if data["cod"] == 200:
            print("\n========== WEATHER REPORT ==========")
            print(f"City         : {data['name']}")
            print(f"Country      : {data['sys']['country']}")
            print(f"Temperature  : {data['main']['temp']} °C")
            print(f"Feels Like   : {data['main']['feels_like']} °C")
            print(f"Humidity     : {data['main']['humidity']} %")
            print(f"Pressure     : {data['main']['pressure']} hPa")
            print(f"Weather      : {data['weather'][0]['main']}")
            print(f"Description  : {data['weather'][0]['description']}")
            print(f"Wind Speed   : {data['wind']['speed']} m/s")
            print("====================================")

        else:
            print(data)

    except Exception as e:
        print("\nError:", e)