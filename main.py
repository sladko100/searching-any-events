import requests
import sys
import json

import re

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


# def get_parcel_id_v1():
#     global id_data
#     print("Получение parcel_id в api UNI")
#     # playload = {"numbers": input_data}
#     url = f"https://dashboardapi.unitrade.space/tracking/parcels"
#     for tr in input_data:
#         playload = {"numbers": [tr]}
#         req = requests.post(url, headers=headers, json=playload)
#         print(req.status_code)
#         # print(req.json())
#         id_data.extend((tr, i["id"]) for i in req.json()["data"])
#     # print(*(i['id'] + '\n' for i in req.json()['data']))
#     # id_data = ((input_data[idx], i["id"]) for idx, i in enumerate(req.json()["data"], 0))
#     print("parcels_id получены")
#     print(id_data)
#     return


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
        print(f"parcels_id -> {pid}")
        url_main = f"https://dashboardapi.unitrade.space/parcels/{pid}/main-details"
        print("отправка запроса в майн")
        req_main = requests.get(url_main, headers=headers)
        print(req_main.status_code)
        total_main = req_main.json()

        for obj in total:
            dict_events.setdefault((total_main["trackNumber"], pid), []).append(
                obj["description"].strip()
            )
        #     print(f'Тип{obj["type"]}\n{obj["description"]}')
        # print()
        # print('-----------------------')
    # for k, v in dict_events.items():
    #     print(f'{k}:\n{v}')


def get_sorted_res(data):
    with open("pickup_point.txt", "w", encoding="utf-8") as pickup_f:
        filtered = {
            k: v
            for k, v in data.items()
            if any(re.search(r"Pickup point", item) for item in v)
        }
        print(filtered)
        for k, _ in filtered.items():
            pickup_f.write(k + "\n")
        # for k, _ in filter(lambda item: re.search(r"Pickup point", item[1]), data.items()):
        #     pickup_f.write(k)

    # доработать логику, сейчас не работает
    with open("without_int.txt", "w", encoding="utf-8") as with_int:
        filtered = {
            k: v
            for k, v in data.items()
            if (
                any(re.search(r"Pickup point", item) for item in v) != True
                or any(re.search(r"Template for .* not found", item) for item in v)
                != True
            )
            and any(
                re.search(
                    r"The JSON value could not be converted to System.Int32. Path: $.deliveryInfos[1].price | LineNumber: 0 |",
                    item,
                )
                for item in v
            )
        }
        for k, _ in filtered.items():
            with_int.write(k + "\n")


# get_parcel_id()
get_parcel_id()
# print(id_data)
get_events()
dict_events_once = {k[0]: list(set(v)) for k, v in dict_events.items()}
print(dict_events_once)
get_sorted_res(dict_events_once)
