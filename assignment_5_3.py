import numpy as np
import csv
import random
from datetime import datetime, timedelta

def generate_weather_data(num_days=30):
    weather_data = []
    start_date = datetime(2024, 1, 1)
    for i in range(num_days):
        date = (start_date + timedelta(days=i)).strftime("%Y-%m-%d")
        high_temp = round(random.uniform(25, 38), 1)
        lowest_temp = round(random.uniform(15,high_temp-5),1)
        humidity = random.randint(45, 95)
        rain_fall = random.uniform(0,20)

        weather_data.append((date,high_temp,lowest_temp,humidity,rain_fall))
    return weather_data

def save_weather_to_csv(weather_data, filename):

    with open(filename,"w",newline="") as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(["date","high_temp","lowest_temp","humidity","rain_fall"])
        writer.writerows(weather_data)
    
    print(f"file saved as {filename}")
        

def load_weather_from_csv(filename="weather_data.csv"):
    data_from_csv =[]
    with open(filename,"r") as csvfile:
        reader = csv.reader(csvfile)
        next(reader)
        for data in reader:
            data_from_csv.append(
                (
                    data[0],
                    float(data[1]),
                    float(data[2]),
                    int(data[3]),
                    float(data[4])
                )
            )
    
    return data_from_csv
def calculate_daily_average_temp(day_data):
    _, high, low, _, _ = day_data
    return round((high + low) / 2, 2)

def find_extreme_days(weather_data):
    hottest_day = max(weather_data, key=lambda x: x[1])
    coldest_day = min(weather_data, key=lambda x: x[2])
    wettest_day = max(weather_data, key=lambda x: x[4])

    return hottest_day, coldest_day, wettest_day


def calculate_weekly_summary(weather_data):
    summary = []

    for i in range(0, len(weather_data), 7):
        week = weather_data[i:i+7]

        avg_high = round(sum(day[1] for day in week) / len(week), 2)
        avg_low = round(sum(day[2] for day in week) / len(week), 2)
        total_rain = round(sum(day[4] for day in week), 2)

        summary.append({
            "week": len(summary) + 1,
            "avg_high": avg_high,
            "avg_low": avg_low,
            "total_rainfall": total_rain
        })

    return summary




save_weather_to_csv(generate_weather_data(),"weather_data.csv")

load_weather_from_csv()

print(calculate_daily_average_temp(load_weather_from_csv()[0]))

print(find_extreme_days(load_weather_from_csv()))

print(calculate_weekly_summary(load_weather_from_csv()))


