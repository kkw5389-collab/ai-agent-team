print("")
import os
import sys
import urllib.request
import json
import requests

client_id = "5ZVSY6k06TO2UNTdua0g"
client_secret = "qDGN8j9CQl"
encText = urllib.parse.quote("둠스데이")
url = "https://openapi.naver.com/v1/search/blog?query=" + encText # JSON 결과
# url = "https://openapi.naver.com/v1/search/blog.xml?query=" + encText # XML 결과
request = urllib.request.Request(url)
request.add_header("X-Naver-Client-Id",client_id)
request.add_header("X-Naver-Client-Secret",client_secret)
response = urllib.request.urlopen(request)
rescode = response.getcode()
if(rescode==200):
    response_body = response.read()
    text = response_body.decode('utf-8')
    text_list = json.loads(text) 
else:
    print("Error Code:" + rescode)

print(type(text_list))

for i in text_list["items"]:
    lists = []
    lists.append(i["title"])
    print(lists)

print(lists)



print("")
print("------------------바꿔 보기----------------------")
import requests

url = "https://openapi.naver.com/v1/search/blog"

headers = {
    "X-Naver-Client-Id": client_id,
    "X-Naver-Client-Secret": client_secret
}

params = {
    "query": "둠스데이"
    # "display": "5"
}

response = requests.get(url, headers=headers, params=params)

if response.status_code == 200:
    text_list = response.json()


    for i in text_list["items"]:
    
        print(i["title"])

else:
    print("Error Code:", response.status_code)