import requests

url = "http://localhost:8080"
try:
    r = requests.get(url, timeout=5)
    if r.status_code == 200:
        print("App is UP ✅")
    else:
        print(f"App is DOWN ❌ | Status Code: {r.status_code}")
except Exception as e:
    print("App is DOWN ❌ | Error:", e)
