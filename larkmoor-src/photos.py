# Photographs used on Larkmoor's website. All come from Unsplash (unsplash.com) and are used
# under the Unsplash License, which allows free use. None shows a Larkmoor home: there are none.
# name -> Unsplash photo id. `python3 photos.py` fetches any that are missing.
import os, subprocess, sys
PHOTOS = {
    "hero-home": "1549517045-bc93de075e53", "ext-jb": "1570129477492-45c003edd2be", "ext-two-story": "1625602812206-5ec545ca1231",
    "ext-wh2": "1605276374104-dee2a0ed3cd6", "ext-rambler": "1599427303058-f04cbcf4756f", "ext-hf": "1598228723793-52759bba239c",
    "street": "1628624747186-a941c476b7ef", "ext-three": "1605146769289-440113cc3d00", "ext-path": "1592595896551-12b371d546d5",
    "ext-pond": "1602941525421-8f8b81d3edbb", "porch": "1560184897-ae75f418493e", "townhomes": "1567496898669-ee935f5f647a",
    "kitchen-1": "1484154218962-a197022b5858", "kitchen-2": "1507089947368-19c1da9775ae", "kitchen-3": "1556911220-bff31c812dba",
    "kitchen-4": "1556912173-3bb406ef7e77", "kitchen-5": "1600489000022-c2086d79f9d4", "kitchen-6": "1600585152220-90363fe7e115",
    "kitchen-7": "1565538810643-b5bdb714032a", "kitchen-8": "1601760562234-9814eea6663a", "kitchen-9": "1556909212-d5b604d0c90d",
    "living-1": "1560185127-6ed189bf02f4", "living-2": "1560448204-e02f11c3d0e2", "living-3": "1598928506311-c55ded91a20c",
    "living-4": "1600121848594-d8644e57abab", "living-5": "1600210492486-724fe5c67fb0", "living-6": "1600566753086-00f18fb6b3ea",
    "living-7": "1617806118233-18e1de247200", "living-8": "1560185007-cde436f6a4d0", "living-9": "1560185008-b033106af5c3",
    "living-10": "1565182999561-18d7dc61c393", "living-11": "1613545325278-f24b0cae1224", "living-12": "1616137466211-f939a420be84",
    "living-13": "1616486338812-3dadae4b4ace", "living-14": "1618221195710-dd6b41faaea6", "living-15": "1622866306950-81d17097d458",
    "empty-room": "1630699144867-37acec97df5a", "bed-1": "1560185893-a55cbc8c57e8", "bed-2": "1600607687644-c7171b42498f",
    "bed-3": "1616594039964-ae9021a400a0", "bath-1": "1584622650111-993a426fbf0a", "bath-2": "1560448075-bb485b067938",
    "stairs": "1600047508788-786f3865b4b9", "office": "1600494603989-9650cf6ddd3d", "keys-1": "1560518883-ce09059eeffa",
    "keys-2": "1560520653-9e0e4c89eb11", "plans": "1503387762-592deb58ef4e", "build-1": "1541888946425-d81bb19240f5",
    "build-2": "1589939705384-5185137a7f0f", "playground": "1575783970733-1aaedde1db74", "park-path": "1519331379826-f10be5486c6f",
}
BIG = ["hero-home", "ext-jb", "ext-pond", "townhomes", "ext-hf", "street", "ext-path", "porch", "kitchen-8", "build-2", "keys-1", "ext-three", "living-4", "plans"]
if __name__ == "__main__":
    out = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "larkmoor", "assets", "photos")); os.makedirs(out, exist_ok=True)
    bad = []
    for name, pid in PHOTOS.items():
        for w, h, suffix in [(800, 533, ""), (1600, 760, "-wide")]:
            if suffix and name not in BIG: continue
            f = f"{out}/{name}{suffix}.jpg"
            if os.path.exists(f) and os.path.getsize(f) > 5000: continue
            url = f"https://images.unsplash.com/photo-{pid}?w={w}&h={h}&fit=crop&q=68&fm=jpg"
            r = subprocess.run(["curl", "-sS", "-L", "--max-time", "40", "-o", f, "-w", "%{http_code}", url], capture_output=True, text=True)
            if r.stdout.strip() != "200": bad.append((name, r.stdout, r.stderr[:80]))
    print("missing:", bad)
