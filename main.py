import requests
from datetime import datetime

GENDER = "YOUR GENDER"
WEIGHT_KG = "YOUR WEIGHT IN KG"
HEIGHT_CM = "YOUR HEIGHT IN CM"
AGE = "YOUR AGE"

APP_ID = "app_fb5133ba864f4a05abdc5ca4"
API_KEY = "nix_live_aYVOMYuIE9qEiWH4Zv0xFfvOMRrcVTl4"

exercise_endpoint = "https://app.100daysofpython.dev/v1/nutrition/natural/exercise"
sheet_endpoint = "https://api.sheety.co/7090a37b17c2f85da66b55034e4086f1/myWorkouts/workouts"
exercise_text = input("Tell me which exercises you did: ")

headers = {
    "x-app-id": APP_ID,
    "x-app-key": API_KEY,
}

parameters = {
    "query": exercise_text,
    "gender": GENDER,
    "weight_kg": WEIGHT_KG,
    "height_cm": HEIGHT_CM,
    "age": AGE,
}

response = requests.post(exercise_endpoint, json=parameters, headers=headers)
result = response.json()
print(result)


today_date = datetime.now().strftime("%d/%m/%Y")
now_time = datetime.now().strftime("%X")

for exercise in result["exercises"]:
    sheet_inputs = {
        "workout": {
            "date": today_date,
            "time": now_time,
            "exercise": exercise["name"].title(),
            "duration": exercise["duration_min"],
            "calories": exercise["nf_calories"]
        }
    }

    sheet_response = requests.post(sheet_endpoint, json=sheet_inputs)

    print(sheet_response.text)



USERNAME = "YOuR USERNAME"
PASSWORD = "YOUR PASSWORD"

authorization_header = {
'Authorization': 'Basic UmlzaGFiaEFnYTpSNHMyK2NMazZFNCFsU3c='
}
response = requests.post(sheet_endpoint, json=sheet_inputs,auth=(USERNAME,PASSWORD),headers=authorization_header)

