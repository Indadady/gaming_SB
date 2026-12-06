# -*- coding: utf-8 -*-
import json, re, urllib.parse, pathlib

path = pathlib.Path("js/landmarks.js")
text = path.read_text(encoding="utf-8")

def wrap(m):
    url = m.group(1)
    if "wsrv.nl" in url:
        return m.group(0)
    proxied = "https://wsrv.nl/?url=" + urllib.parse.quote(url, safe="") + "&w=960&h=640&fit=cover&output=jpg"
    return 'image:"' + proxied + '"'

new_text, n = re.subn(r'image:"([^"]+)"', wrap, text)
path.write_text(new_text, encoding="utf-8")
print("wrapped", n)
