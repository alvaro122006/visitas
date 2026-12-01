import os, requests

URL = os.environ["ENLACE"]
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"

s = requests.Session()
r = s.get(URL, headers={
    "User-Agent": UA,
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "es-ES,es;q=0.9",
    "Referer": "https://www.google.com/",
}, timeout=20, allow_redirects=True)

print("STATUS:", r.status_code)
print("FINAL:", r.url)
print("HISTORIAL:")
for h in r.history:
    print(" ", h.status_code, h.headers.get("Location"))
print("COOKIES:", s.cookies.get_dict())
print("LEN:", len(r.text))
print("TIENE_NOMBRE:", "Alvaro" in r.text)
print("---- BODY ----")
print(r.text[:1200])
