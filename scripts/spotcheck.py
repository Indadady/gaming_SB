import re, urllib.request, ssl
t = open("js/landmarks.js", encoding="utf-8").read()
imgs = re.findall(r'image:"([^"]+)"', t)
names = re.findall(r'name:"([^"]+)"', t)
print("count", len(imgs), len(names))
ctx = ssl.create_default_context()
for i in [0, 1, 5, 50, 99]:
    u = imgs[i]
    req = urllib.request.Request(u, method="HEAD", headers={"User-Agent": "gaming_SB/1.0"})
    with urllib.request.urlopen(req, context=ctx, timeout=25) as r:
        print(r.status, r.headers.get("Content-Type"), names[i])
