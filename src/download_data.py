from pathlib import Path
import urllib.request
URL = "https://archive.ics.uci.edu/static/public/352/online%20retail.zip"
OUT = Path("data/online_retail.zip")
OUT.parent.mkdir(exist_ok=True)
urllib.request.urlretrieve(URL, OUT)
print(f"Downloaded: {OUT}")
