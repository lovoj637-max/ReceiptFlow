from bs4 import BeautifulSoup
import requests
import pandas as pd

url= "https://www.raymourflanigan.com/mattresses/medium-memory-foam-mattresses/sleep-by-raymour-flanigan-medium-memory-foam-mattress-100089434?_gl=1*1vyspt6*_up*MQ..&gclid=1264324abf1e11aa8c5f58926541b0d5&gclsrc=3p.ds"

headers={ 
    "Use-Header":"Moxilla/50.0 (Window NT 10.0; win64; x64) AppleWebKit/537.36 (KHTML, Like Gecko) Chrome/120.0.0.0 Safari/537.36"
}
result=requests.get(url,headers)
if result.status_code==200:
 doc=BeautifulSoup(result.text, "html.parser")
 prices=doc.find_all(string="$")
 if prices:
   parent=prices[0].parent
   print("Found prices parent element")
   print(parent)
 else: 
  print("price element $ not found might in jva language")
else:
  print(f"access blocked or page faail to load. Status code {result.status_code}")






