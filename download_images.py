"""Download menu food photos into static/images/menu."""

import urllib.request
from pathlib import Path

out = Path(__file__).parent / "static" / "images" / "menu"
out.mkdir(parents=True, exist_ok=True)

images = {
    "tacos1.jpg": "https://images.unsplash.com/photo-1565299585323-38d6b0865b47?auto=format&fit=crop&w=800&q=80",
    "tacos2.jpg": "https://images.unsplash.com/photo-1551504734-5ee1c4a1479b?auto=format&fit=crop&w=800&q=80",
    "tacos3.jpg": "https://images.unsplash.com/photo-1599974579688-8dbdd335c77f?auto=format&fit=crop&w=800&q=80",
    "tacos4.jpg": "https://images.unsplash.com/photo-1613514785940-daed07799d9b?auto=format&fit=crop&w=800&q=80",
    "tacos5.jpg": "https://images.unsplash.com/photo-1504545102780-26774c1bb073?auto=format&fit=crop&w=800&q=80",
    "burrito1.jpg": "https://images.unsplash.com/photo-1626700051175-6818013e1d4f?auto=format&fit=crop&w=800&q=80",
    "bowl.jpg": "https://images.unsplash.com/photo-1546069901-ba9599a7e63c?auto=format&fit=crop&w=800&q=80",
    "salad.jpg": "https://images.unsplash.com/photo-1512621776951-a57141f2eefd?auto=format&fit=crop&w=800&q=80",
    "burger1.jpg": "https://images.unsplash.com/photo-1568901346375-23c9450c58cd?auto=format&fit=crop&w=800&q=80",
    "burger2.jpg": "https://images.unsplash.com/photo-1553979459-d2229ba7433b?auto=format&fit=crop&w=800&q=80",
    "burger3.jpg": "https://images.unsplash.com/photo-1551782450-a2132b4ba21d?auto=format&fit=crop&w=800&q=80",
    "burger4.jpg": "https://images.unsplash.com/photo-1572802419224-296b0aeee0d9?auto=format&fit=crop&w=800&q=80",
    "burger5.jpg": "https://images.unsplash.com/photo-1594212699903-ec8a3eca50f5?auto=format&fit=crop&w=800&q=80",
    "chicken_burger.jpg": "https://images.unsplash.com/photo-1606755962773-d324e0a13086?auto=format&fit=crop&w=800&q=80",
    "sandwich.jpg": "https://images.unsplash.com/photo-1539252554453-80ab65ce3586?auto=format&fit=crop&w=800&q=80",
    "sandwich2.jpg": "https://images.unsplash.com/photo-1481070414801-51fd732d7184?auto=format&fit=crop&w=800&q=80",
    "quesadilla.jpg": "https://images.unsplash.com/photo-1618040996337-569817e7a1f5?auto=format&fit=crop&w=800&q=80",
    "nachos.jpg": "https://images.unsplash.com/photo-1513456852971-30c0b8199d4d?auto=format&fit=crop&w=800&q=80",
    "fries.jpg": "https://images.unsplash.com/photo-1573080496219-bb080dd4f877?auto=format&fit=crop&w=800&q=80",
    "steak.jpg": "https://images.unsplash.com/photo-1544025162-d76694265947?auto=format&fit=crop&w=800&q=80",
    "meat.jpg": "https://images.unsplash.com/photo-1529692236671-f1f6cf9683ba?auto=format&fit=crop&w=800&q=80",
    "fish.jpg": "https://images.unsplash.com/photo-1519708227418-c8fd9a32b7a2?auto=format&fit=crop&w=800&q=80",
    "wings.jpg": "https://images.unsplash.com/photo-1527477396000-e27173b8ba48?auto=format&fit=crop&w=800&q=80",
    "nuggets.jpg": "https://images.unsplash.com/photo-1562967914-608f82629710?auto=format&fit=crop&w=800&q=80",
    "corn.jpg": "https://images.unsplash.com/photo-1551754655-cd27e38d2076?auto=format&fit=crop&w=800&q=80",
    "churro.jpg": "https://images.unsplash.com/photo-1481391319762-47dff72954d9?auto=format&fit=crop&w=800&q=80",
    "soup.jpg": "https://images.unsplash.com/photo-1547592166-23ac45744acd?auto=format&fit=crop&w=800&q=80",
    "wings2.jpg": "https://images.unsplash.com/photo-1567620832903-9fc6debc209f?auto=format&fit=crop&w=800&q=80",
    "crispy_taco.jpg": "https://images.unsplash.com/photo-1552332386-f8dd00dc2f85?auto=format&fit=crop&w=800&q=80",
    "burrito2.jpg": "https://images.unsplash.com/photo-1662116765994-1d5d8c4b8c5e?auto=format&fit=crop&w=800&q=80",
}

opener = urllib.request.build_opener()
opener.addheaders = [
    (
        "User-Agent",
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    ),
    ("Accept", "image/avif,image/webp,image/apng,image/*,*/*;q=0.8"),
]
urllib.request.install_opener(opener)

ok, fail = [], []
for name, url in images.items():
    path = out / name
    try:
        urllib.request.urlretrieve(url, path)
        size = path.stat().st_size
        if size < 5000:
            path.unlink(missing_ok=True)
            fail.append((name, f"too small ({size})"))
            print(f"FAIL {name}: too small ({size})")
        else:
            ok.append(name)
            print(f"OK  {name} ({size})")
    except Exception as e:
        fail.append((name, str(e)))
        print(f"FAIL {name}: {e}")

print(f"\nDownloaded {len(ok)} / {len(images)}")
for n, e in fail:
    print(f"  fail: {n}: {e}")
