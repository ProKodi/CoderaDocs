



import requests



def main():
    print("main run")
    '''headers = {
        'authority': 'api.youtubemultidownloader.com',
        'sec-ch-ua': '" Not A;Brand";v="99", "Chromium";v="98", "Yandex";v="22"',
        'accept': 'application/json, text/javascript, */*; q=0.01',
        'dnt': '1',
        'sec-ch-ua-mobile': '?0',
        'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) '
                      'Chrome/98.0.4758.141 YaBrowser/22.3.3.852 Yowser/2.5 Safari/537.36',
        'sec-ch-ua-platform': '"Windows"',
        'origin': 'https://youtubemultidownloader.net',
        'sec-fetch-site': 'cross-site',
        'sec-fetch-mode': 'cors',
        'sec-fetch-dest': 'empty',
        'referer': 'https://youtubemultidownloader.net/',
        'accept-language': 'ru,en;q=0.9,uk;q=0.8',
    }'''

    '''params = {
        'url': url,
        'nextPageToken': '',
    }'''

    # response = requests.get('https://api.youtubemultidownloader.com/playlist', params=params, headers=headers).json()
    
    response = requests.get('http://127.0.0.1:8000/').json()
    print(response)

    response = requests.get('http://127.0.0.1:8000/users/45').json()
    print(response)

    data = {
        "text": "hello",
        "user_id": 1
    }
    r = requests.post("http://127.0.0.1:8000/analyze", json=data)
    print(r.json())


    print(
        requests.post(
            "http://127.0.0.1:8000/test",
            json={"text": "hello", "age": 25}
        ).json()
    )

    print(
        requests.post(
            "http://127.0.0.1:8000/raw",
            json={"anything": "yes", "numbers": [1,2,3]}
        ).json()
    )

    print(
        requests.get(
            "http://127.0.0.1:8000/search",
            params={"q": "python", "page": 2}
        ).json()
    )
    

if __name__ == "__main__":
    main()