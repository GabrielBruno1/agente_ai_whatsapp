
import os
from dotenv import load_dotenv
import requests
import base64
from banco_mensagens.banco_mensagens import ChatWhatsapp

load_dotenv()



class EvolutionApi:


    def __init__(self):
        self.__url_api = "http://evolution_api:8080"
        self.__instancia = "bruno_tech"
        self.__api_key = os.getenv("AUTHENTICATION_API_KEY")
        self.__headers =   {
            "apikey": self.__api_key,
            "Content-Type":"application/json"}
        

    def enviar_mensagem(self, numero, mensagem):
        url = f"{self.__url_api}/message/sendText/{self.__instancia}"

        payload = {"number": numero, "text":mensagem, "delay":2000} #delay serve para simular a digitação
        requests.post(url=url, headers=self.__headers, json=payload)


    def enviar_audio(self, numero, audio):
        url = f"{self.__url_api}/message/sendWhatsAppAudio/{self.__instancia}"
        
        with open(audio, "rb") as audio_file:
          audio_base64 = base64.b64encode(audio_file.read()).decode("utf-8")
        
        
        payload = {"number":numero, "audio": audio_base64}
        requests.post(url=url, headers=self.__headers, json=payload)




        

    