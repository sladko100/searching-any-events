import requests
import sys
import json

# import re
# import pandas


with open("input_data.txt", "r", encoding="utf-8") as f_input:
    print("Чтение файла...")
    input_data = list(
        set(filter(lambda x: x != "", [line.strip() for line in f_input]))
    )
    print("Файл прочитан и отфильтрован")

headers = {
    "Authorization": f"Bearer {input('your bearer token without word - Bearer! \n-> ')}",
    "Content-Type": "application/json",
}

id_data = []


def get_parcel_id():
    global id_data
    print("Получение parcel_id в api UNI")
    playload = {"numbers": input_data}
    url = f"https://dashboardapi.unitrade.space/tracking/parcels"
    req = requests.post(url, headers=headers, json=playload)
    print(req.status_code)
    # print(*(i['id'] + '\n' for i in req.json()['data']))
    id_data = (i["id"] for i in req.json()["data"])
    print("parcels_id получены")
    return


dict_events = {}


def get_events():
    global dict_events
    print("получение событий")
    for pid in id_data:
        print()
        url = f"https://dashboardapi.unitrade.space/parcels/{pid}/events"
        req = requests.get(url, headers=headers)
        total = req.json()
        print(req.status_code)
        print(f"parcels_id - {pid}")

        for obj in total:
            dict_events.setdefault(pid, []).append(obj["description"].strip())
        #     print(f'Тип{obj["type"]}\n{obj["description"]}')
        # print()
        # print('-----------------------')
    # for k, v in dict_events.items():
    #     print(f'{k}:\n{v}')


get_parcel_id()
# print(id_data)
get_events()
dict_events_once = {k: list(set(v)) for k, v in dict_events.items()}
print(dict_events_once)
