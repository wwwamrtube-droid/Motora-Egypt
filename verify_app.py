from app import create_app

app = create_app()
client = app.test_client()
results = {
    'health': client.get('/health').status_code,
    'home': client.get('/').status_code,
    'cars': client.get('/cars').status_code,
    'login': client.get('/admin/login').status_code,
}
print(results)
with open(r'C:\Users\computer\source\motora-egypt\verify_output.json', 'w', encoding='utf-8') as f:
    import json
    json.dump(results, f, ensure_ascii=False)
