from time import sleep
import json
import requests

def make_dir(path):
    yd_token = input('Введите токен яндекс диска: ')
    yd_url = 'https://cloud-api.yandex.net/v1/disk/resources'
    params = {'path': f'{path}'}
    headers = {'Authorization': f'OAuth {yd_token}'}
    response = requests.put(yd_url, params=params, headers=headers)
make_dir('PD-132')
def upload_file():
    yd_token = input('Введите токен яндекс диска: ')
    cat_say = input('Кошка скажет:')
    cat_url = f'https://cataas.com/cat/cute/says/{cat_say}'
    yd_url = 'https://cloud-api.yandex.net/v1/disk/resources/upload'
    yd_url_1 = 'https://cloud-api.yandex.net/v1/disk/resources'
    params = {'path': f'PD-132/{cat_say}', 'url' : cat_url}
    params_1 = {'path': f'PD-132/{cat_say}'}
    headers = {'Authorization': f'OAuth {yd_token}'}
    response = requests.post(yd_url, params = params, headers=headers)
    if response.status_code == 202:
        print('Файл загружен')
        sleep(1)
        response = requests.get(yd_url_1, params = params_1, headers=headers)
        file_atribut = response.json()
        for key in (list(file_atribut.keys())):
            if key != 'name' and key != 'path' and key != 'size':
                del file_atribut[key]
        with open(f'{cat_say}.json', 'w') as f:
            json.dump(file_atribut, f, ensure_ascii='false', indent=4)
upload_file()
#y0__xDV66wJGNuWAyCVx_WxFA5fikmMlG-Ecq_13rk7QGW3rKS1