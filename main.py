from src import API, Aeroplanes, Aeroplanes, get_user_input_data, JsonFile


def main():
    openstreetmap_url = 'https://nominatim.openstreetmap.org/search'
    opensky_url = 'https://opensky-network.org/api/states/all?'
    api = API(openstreetmap_url, opensky_url)
    file = JsonFile('data/test.json')

    user_input = get_user_input_data()
    data = api.get(user_input['country'])
    aeroplanes = Aeroplanes()
    aeroplanes.from_list_dict(data)
    aeroplanes.sort(user_input['velocity_rate'], user_input['vertical_rate'])
    #aeroplanes.get_top_aeroplanes(user_input['top_n'])