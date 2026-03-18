import requests
import base64

with open("img.png", "rb") as arquivo:
    arq_binary = arquivo.read()
    arq_b64 = base64.b64encode(arq_binary).decode("utf-8")

url = "http://127.0.0.1:8080/message/sendMedia/gia"

payload = {
    "number": "numero que deseja enviar",
    "mediaMessage": {
        "mediatype": "image",
        "fileName": "image.jpg",
        "caption": "teste",
        "media": arq_b64
    },
}
headers = {
    "apikey": "1234",
    "Content-Type": "application/json"
}

response = requests.request("POST", url, json=payload, headers=headers)

print(response.text)

