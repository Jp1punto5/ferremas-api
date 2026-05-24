import requests

def obtener_dolar():
    url = "https://mindicador.cl/api/dolar"

    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()
        return data['serie'][0]

    return None