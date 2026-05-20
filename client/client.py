import time
import urllib.request

WEB_URL = "http://web:5000/"

while True:
    try:
        response = urllib.request.urlopen(WEB_URL, timeout=3)
        print(f"[client] OK | status={response.status}", flush=True)
    except Exception as e:
        print(f"[client] ERROR | {e}", flush=True)
    time.sleep(5)