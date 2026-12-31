import json
from app import create_app

app = create_app()
client = app.test_client()
result = {
    'health': client.get('/health').status_code,
    'home': client.get('/').status_code,
    'cars': client.get('/cars').status_code,
    'login': client.get('/admin/login').status_code,
    'not_found': client.get('/not-real-page-123456').status_code,
}
print(json.dumps(result, ensure_ascii=False))
with open('smoke_result.json', 'w', encoding='utf-8') as fh:
    json.dump(result, fh, ensure_ascii=False)
