import requests
import time
from fake_useragent import UserAgent
url="https://www.flipkart.com/headset/earphones/pr?sid=fcn,821&otracker=categorytree"
r=requests.get(url)
with open("file.html","w", encoding="utf-8") as f:
    f.write(r.text)