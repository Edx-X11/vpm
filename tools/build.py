#!/usr/bin/env python3
# Builds vpm.etworks.xyz: one VRChat Creator Companion listing for every E_DX package. (c) 2026 Maddie/Matta (E_DX). MIT.
"""Combines the listings in sources.json into _site/vpm.json, plus a page that lists the packages.

  python3 tools/build.py                      fetch every listing and build _site/
  python3 tools/build.py --from DIR           read the listings from DIR/<n>.json instead (n = position in sources.json)

A package's zip is not copied: each version keeps the url and zipSHA256 its own project published, so VCC downloads
it from there. If a listing can't be fetched the build fails, so a bad run never publishes a listing with packages missing.
"""
import html, json, os, re, shutil, sys, urllib.parse, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NAME = re.compile(r"^[a-z0-9][a-z0-9._-]*$")
VERSION = re.compile(r"^\d+\.\d+\.\d+(?:[-+][0-9A-Za-z.-]+)?$")

def vkey(v):
    core, _, pre = v.partition("-")
    return tuple(int(x) for x in core.split("+")[0].split(".")), pre == "", pre

def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "vpm.etworks.xyz build"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)

def merge(config, listings):
    packages, owners, carried = {}, {}, {}
    for src, data in zip(config["sources"], listings):
        home = urllib.parse.urlsplit(src["home"]).netloc
        for name, pkg in data.get("packages", {}).items():
            if not NAME.match(name):
                sys.exit(f"{src['project']}: bad package name {name!r}")
            versions = pkg.get("versions", {})
            # A listing may carry a copy of a package it depends on (Daily Baa lists Udon Core so VCC can install it).
            # Its downloads point at the project that owns it; only that project's listing claims the package.
            own = any(urllib.parse.urlsplit(str(e.get("url", ""))).netloc == home for e in versions.values())
            if own:
                if name in owners and owners[name] != src["project"]:
                    sys.exit(f"{name} is in both {owners[name]} and {src['project']}: one listing must own it")
                owners[name] = src["project"]
            for ver, entry in versions.items():
                if not VERSION.match(ver) or entry.get("version") != ver or entry.get("name") != name:
                    sys.exit(f"{src['project']}: {name} {ver} doesn't match its own manifest")
                if not str(entry.get("url", "")).startswith("https://"):
                    sys.exit(f"{src['project']}: {name} {ver} has no https download")
                carried.setdefault(name, src["project"])
                have = packages.setdefault(name, {"versions": {}})["versions"]
                if own or ver not in have:
                    have[ver] = entry
    for name, project in carried.items():
        owners.setdefault(name, project)   # a copy whose own listing isn't in sources.json
    if not packages:
        sys.exit("No packages found: refusing to publish an empty listing")
    return packages, owners

ME = "https://maddie.etworks.xyz/#me"
# each package's stable id: the same one its project's own site uses, so search engines join them up
APP_IDS = {"com.edx-x11.videorbi": "https://videorbi.etworks.xyz/#app"}
# packages that are one part of a bigger project: their own id, marked as part of the project's
PART_OF = {"com.edx-x11.commonrbi": "https://videorbi.etworks.xyz/#app", "com.edx-x11.weatherboard": "https://weather.etworks.xyz/#app",
           "com.edx-x11.udoncore": "https://seeds.etworks.xyz/#app", "com.edx-x11.studio": "https://seeds.etworks.xyz/#app",
           "com.edx-x11.seedboard": "https://seeds.etworks.xyz/#app", "com.edx-x11.days": "https://days.etworks.xyz/#app",
           "com.edx-x11.dailybaa": "https://guess.etworks.xyz/#app", "com.edx-x11.arcade": "https://arcade.etworks.xyz/#app",
           "com.edx-x11.atmos": "https://seeds.etworks.xyz/#app", "com.edx-x11.baabucks": "https://seeds.etworks.xyz/#app",
           "com.edx-x11.punked": "https://seeds.etworks.xyz/#app", "com.edx-x11.unxroom": "https://unx.etworks.xyz/#app", "com.edx-x11.unxcity": "https://unx.etworks.xyz/#app", "com.edx-x11.unxos": "https://unx.etworks.xyz/#app", "com.edx-x11.weathered": "https://seeds.etworks.xyz/#app", "com.edx-x11.blocks": "https://seeds.etworks.xyz/#app", "com.edx-x11.worldkit": "https://seeds.etworks.xyz/#app", "com.edx-x11.worldtools": "https://seeds.etworks.xyz/#app"}


def jsonld(config, packages):
    items = []
    for i, name in enumerate(sorted(packages)):
        vers = packages[name]["versions"]
        latest = vers[max(vers, key=vkey)]
        app = {"@type": "SoftwareApplication", "@id": APP_IDS.get(name, "https://vpm.etworks.xyz/#" + name),
               "name": latest["displayName"], "description": latest.get("description", ""), "softwareVersion": latest["version"],
               "applicationCategory": "DeveloperApplication", "operatingSystem": "VRChat (Unity)",
               "offers": {"@type": "Offer", "price": "0", "priceCurrency": "GBP"}, "author": {"@id": ME}}
        if name in PART_OF:
            app["isPartOf"] = {"@id": PART_OF[name]}
        items.append({"@type": "ListItem", "position": i + 1, "item": app})
    graph = [
        {"@type": "Person", "@id": ME, "name": "Maddie/Matta", "alternateName": ["E_DX", "Edx-X11", "Maddie", "Matta"],
         "url": "https://maddie.etworks.xyz/", "sameAs": ["https://github.com/Edx-X11", "https://etworks.xyz/"]},
        {"@type": "CollectionPage", "@id": "https://vpm.etworks.xyz/#page", "url": "https://vpm.etworks.xyz/",
         "name": "E_DX VRChat packages", "inLanguage": "en-GB", "author": {"@id": ME}, "publisher": {"@id": ME},
         "description": "One VRChat Creator Companion (VCC) listing for every VRChat package by Maddie/Matta (E_DX).",
         "isPartOf": {"@id": "https://etworks.xyz/#site"},
         "mainEntity": {"@type": "ItemList", "numberOfItems": len(items), "itemListElement": items}},
    ]
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=1).replace("</", "<\\/")


def page(config, packages, owners):
    rows = []
    for name in sorted(packages, key=lambda n: packages[n]["versions"][max(packages[n]["versions"], key=vkey)]["displayName"].lower()):
        vers = packages[name]["versions"]
        latest = vers[max(vers, key=vkey)]
        src = next(s for s in config["sources"] if s["project"] == owners[name])
        deps = latest.get("vpmDependencies") or {}
        need = ", ".join(f"{html.escape(k)} {html.escape(v)}" for k, v in sorted(deps.items())) or "nothing else"
        rows.append(
            f'<li><div class="pkg-head"><h3>{html.escape(latest["displayName"])}</h3>'
            f'<span class="ver">{html.escape(latest["version"])}</span></div>'
            f'<p>{html.escape(latest.get("description", ""))}</p>'
            f'<p class="meta"><code>{html.escape(name)}</code><span>Needs {need}</span>'
            f'<span>Part of <a href="{html.escape(src["home"])}">{html.escape(src["project"])}</a></span></p></li>')
    url = config["listing"]["url"]
    tpl = open(os.path.join(ROOT, "site", "index.template.html"), encoding="utf-8").read()
    return (tpl.replace("@LISTING@", html.escape(url))
               .replace("@ADD@", "vcc://vpm/addRepo?url=" + urllib.request.quote(url, safe=""))
               .replace("@COUNT@", str(len(packages)))
               .replace("@PACKAGES@", "\n".join(rows))
               .replace("@JSONLD@", jsonld(config, packages)))

def main():
    config = json.load(open(os.path.join(ROOT, "sources.json"), encoding="utf-8"))
    if "--from" in sys.argv:
        d = sys.argv[sys.argv.index("--from") + 1]
        listings = [json.load(open(os.path.join(d, f"{i}.json"), encoding="utf-8")) for i in range(len(config["sources"]))]
    else:
        listings = []
        for s in config["sources"]:
            try:
                listings.append(fetch(s["listing"]))
            except Exception as e:
                # A new project's listing may not be served yet; "optional" lets the build go on without it.
                if not s.get("optional"):
                    raise
                print(f"note: {s['project']} listing not reachable yet ({e}); skipped")
                listings.append({"packages": {}})
    packages, owners = merge(config, listings)

    out = os.path.join(ROOT, "_site")
    shutil.rmtree(out, ignore_errors=True)
    shutil.copytree(os.path.join(ROOT, "site"), out, ignore=shutil.ignore_patterns("index.template.html"))
    with open(os.path.join(out, "vpm.json"), "w", encoding="utf-8") as f:
        json.dump(dict(config["listing"], packages=packages), f, indent=2, ensure_ascii=False)
    with open(os.path.join(out, "index.html"), "w", encoding="utf-8") as f:
        f.write(page(config, packages, owners))
    with open(os.path.join(out, "robots.txt"), "w") as f:
        f.write("User-agent: *\nAllow: /\n\nSitemap: https://vpm.etworks.xyz/sitemap.xml\n")
    with open(os.path.join(out, "sitemap.xml"), "w") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                "  <url><loc>https://vpm.etworks.xyz/</loc></url>\n</urlset>\n")
    print(f"Built _site/: {len(packages)} packages from {len(listings)} listings.")

if __name__ == "__main__":
    main()
