import json, time, urllib.request, ssl
cfg = json.load(open(__file__.rsplit("/",1)[0] + "/cluster.json"))
for m in cfg["allowlist"]:
    url = m["base"] + m["probe"]
    t = time.time()
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "curl/8.0"}), timeout=15) as r:
            body = json.loads(r.read().decode())
            ok = all(body.get(k) == v for k, v in m["expect"].items())
            print(m["name"], r.status, round(time.time()-t,3), "OK" if ok else "MISMATCH", body.get("name"))
    except Exception as e:
        print(m["name"], "FAIL", round(time.time()-t,3), e)
