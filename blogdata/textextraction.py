from bs4 import BeautifulSoup
import re
import json

with open('data/blogdata.xml', 'r', encoding='utf-8') as f:
    data = f.read()

Bs_data = BeautifulSoup(data, "xml")
b_unique = Bs_data.find_all('item')

raw_text_entries = []

for x in b_unique:
    b_itemdesc = x.find("encoded")
    b_title = x.find("title")
    title = None
    text = None
    if b_title:
        title = b_title.get_text(strip=True)

    if b_itemdesc:
        text = b_itemdesc.get_text(strip=True)

    if text and text != "":
        if title[0] == "D":
            raw_text_entries.append([text, title])

output = {}

for i in range(len(raw_text_entries)):
    paragraphs = re.findall("(<p>.*<\/p>)", raw_text_entries[i][0])
    images = re.findall("\/([^\/]*\.jpg)", raw_text_entries[i][0])
    output[i] = {"title" : raw_text_entries[i][1],
                 "paragraphs":paragraphs,
                 "imagenames": images}

json_str = json.dumps(output, indent=4)
with open("output.json", "w") as f:
    f.write(json_str)