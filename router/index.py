import os
import random
import requests

BACKENDS = os.getenv('BACKENDS', '')

def handler(event, context):
    backends = [b.strip() for b in BACKENDS.split(',') if b.strip()]
    chosen = random.choice(backends)
    backend_url = f'https://functions.yandexcloud.net/{chosen}'

    data = {
        "path": event.get('url', '/'), 
        "httpMethod": event.get('httpMethod', 'GET'),
        "body": event.get('body')
    }

    res = requests.post(backend_url, headers={"Content-Type":'application/json'}, json=data)
    return {
        "statusCode": res.status_code,
        "headers": {"Content-Type":'application/json'},
        "body": res.text
    }
