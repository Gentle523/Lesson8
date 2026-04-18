import requests

responce=requests.get("https://coinmarketcap.com/")
#print(responce.text)
responce_parse=responce.text.split("<span>")
for parse_elem in responce_parse:
    if parse_elem.startswith("$"):
        for parse_elem_2 in parse_elem.split("</span>"):
          if parse_elem_2.startswith("$"):
              print(parse_elem_2)
              bitcoin=parse_elem_2[3]

print(bitcoin)