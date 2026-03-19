import http.client
import json


conn = http.client.HTTPSConnection("air-quality.p.rapidapi.com")

headers = {
    'x-rapidapi-key': "fb3a733960msh8911adf6fd8b349p137924jsn69d5b4ddb86a",
    'x-rapidapi-host': "air-quality.p.rapidapi.com"
}
conn.request("GET", f"/current/airquality?lon={77.216721}&lat={28.644800}", headers=headers)

def returnAQI():

    res = conn.getresponse()
    hex_dat = res.read()

    dat = json.loads(hex_dat.decode("utf-8"))
    print(dat)
    return dat['data'][0]['aqi'] 