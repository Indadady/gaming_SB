import json, re, urllib.request, urllib.parse, ssl

src = open("js/landmarks.js", encoding="utf-8").read()
items = re.findall(
    r'L\(\s*"([^"]+)"[\s\S]*?"([^"]+\.(?:jpg|jpeg|png|JPG|JPEG|PNG))"\s*\)',
    src,
)
print("count", len(items))
ctx = ssl.create_default_context()
failed = []
for name, file in items:
    url = (
        "https://wsrv.nl/?url="
        + urllib.parse.quote(
            "https://commons.wikimedia.org/wiki/Special:FilePath/" + file, safe=""
        )
        + "&w=240&output=jpg"
    )
    try:
        req = urllib.request.Request(url, method="HEAD")
        with urllib.request.urlopen(req, context=ctx, timeout=20) as r:
            ctype = r.headers.get("Content-Type", "")
            ok = r.status == 200 and "image" in ctype
            print(("OK" if ok else "FAIL"), r.status, name)
            if not ok:
                failed.append({"name": name, "file": file, "status": r.status, "ctype": ctype})
    except Exception as e:
        print("ERR", name, e)
        failed.append({"name": name, "file": file, "err": str(e)})

open("scripts/landmark-check.json", "w", encoding="utf-8").write(
    json.dumps({"total": len(items), "failed": failed}, ensure_ascii=False, indent=2)
)
print("failed", len(failed))
