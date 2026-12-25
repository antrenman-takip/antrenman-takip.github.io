"""Run before every commit that changes the app: python3 release.py
Raises the version in index.html, sw.js and version.json, so installed copies show the "Yenile" bar.
A changed picture or font needs a new file name (or a new folder, art4), because phones keep the old one."""
import json, os, re
os.chdir(os.path.dirname(os.path.abspath(__file__)))
v = json.load(open("version.json"))["v"] + 1 if os.path.exists("version.json") else 4
files = ["./", "manifest.webmanifest", "icon-180.png", "icon-192.png", "icon-512.png"]
files += ["font/" + f for f in sorted(os.listdir("font")) if f.endswith("woff2")] + ["art3/" + f for f in sorted(os.listdir("art3"))]
def put(name, rx, new):
    s, n = re.subn(rx, lambda m: new, open(name, encoding="utf-8").read(), count=1)
    assert n == 1, name
    open(name, "w", encoding="utf-8").write(s)
put("index.html", r"const VER=\d+;", f"const VER={v};")
put("sw.js", r"const V='takip-\d+',F=\[.*?\];", f"const V='takip-{v}',F={json.dumps(files)};")
json.dump({"v": v}, open("version.json", "w"))
print("version", v)
