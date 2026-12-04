print("hi")
import requests
import json

response = requests.get("http://api.open-notify.org/iss-now.json")
print("response status code",response.status_code)
print("Structured Response json",response.json())
print("raw response text:", response.text)

from datetime import datetime
TIME = datetime.fromtimestamp(1795777257)
print("the time the iss rover is moving at:",TIME)

print("response1")
response1 = requests.get("http://api.open-notify.org/fake-api")
print("unknown resource")
print("responese status code:",response1.status_code)

print("=====astro in space========")
response3 = requests.get("http://api.open-notify.org/astros.json")
print("response status code",response3.status_code)
print("Structured Response json",response.json())



print("====get post put patch delete====")

api_url = "https://jsonplaceholder.typicode.com/todos/1"
response4 = requests.get(api_url)
print("response status code:", response4.status_code)
print("structures response json:",response4.json())



postData = {"userId": "1","title":"Buy milk","completed":False}
response5 = requests.post("https://jsonplaceholder.typicode.com/todos", json=postData)
print("response status code:", response5.status_code)
print(" post structures response json:",response5.json())

response6 = requests.get("https://jsonplaceholder.typicode.com/todos/10")
print("response status code:", response6.status_code)
print(" get id10 structures response json:",response5.json())

updatedata = {"userid":1,"title":"car wash","completed":True}
response7 = requests.put("https://jsonplaceholder.typicode.com/todos/10",json=updatedata)
print("response status code:", response7.status_code)

patchdata = {"title":"cleaning and polishing"}
response8 = requests.patch("https://jsonplaceholder.typicode.com/todos/10",json=patchdata)
print("response status code:", response8.status_code)
print("patch structures response json:",response8.json())

#delete sample
response9 = requests.delete("https://jsonplaceholder.typicode.com/todos/10")
print("response status code:", response9.status_code)
print("patch structures response json:",response9.json())


NASA_API_KEY = "phnFTHhctdcBH7dRc8cnjdGBpH6McbMDMGRQ6CtR"
donki_api_URL = "https://api.nasa.gov/DONKI/CMEAnalysis?startDate=2016-09-01&endDate=2016-09-30&mostAccurateOnly=true&speed=500&halfAngle=30&catalog=ALL&api_key=phnFTHhctdcBH7dRc8cnjdGBpH6McbMDMGRQ6CtR"
response10 = requests.get(donki_api_URL)
print("response status code:", response10.status_code)
print(" structures response json:",response10.json())



