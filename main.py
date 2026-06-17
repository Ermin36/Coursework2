from src import API, Aeroplanes, get_user_input_data, JsonFile


def main():
    openstreetmap_url = 'https://nominatim.openstreetmap.org/search'
    opensky_url = 'https://opensky-network.org/api/states/all?'

    api = API(openstreetmap_url, opensky_url)
    aeroplanes = Aeroplanes()
    user_input = get_user_input_data()
    file = JsonFile('data/test.json')

    data = api.get(user_input['country'])

    aeroplanes.from_list_dict(data)
    aeroplanes.sort(user_input['velocity_rate'], user_input['vertical_rate'])

    data_list = aeroplanes.get_top_aeroplanes(user_input['top_n'])

    file.write_file({'aeroplanes': [[item.call_sign, item.country, item.velocity, item.vertical_rate] for item in data_list]})
    n = 1
    for aeroplane in data_list:
        print(f'{n}.\n{str(aeroplane)}')
        n += 1

if __name__ == '__main__':
    main()