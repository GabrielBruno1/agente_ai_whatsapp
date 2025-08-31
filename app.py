from flask import Flask, request, jsonify
from evolution_api.evolution_api import EvolutionApi
from services.converter_texto_em_audio import converter_texto_em_audio
from bot.bot import AIBot
from banco_mensagens.banco_mensagens import ChatWhatsapp
from datetime import datetime

app = Flask(__name__)

@app.route("/chatbot/webhook/messages-upsert", methods=["POST"])
def messages_upsert():
    dados = request.json

    ev1 = EvolutionApi()
    bot1 = AIBot()
    w1 = ChatWhatsapp()

    w1.adicionar_mensagem(numero=dados["data"]["key"]["remoteJid"][:13], mensagem=dados["data"]["message"]["conversation"], tipo="user", timestamp=datetime.now())

    historico_de_mensagem = w1.historico("5511932780323")

    reposta_da_llm = bot1.invoke(question=dados["data"]["message"]["conversation"], historico_de_mensagens=historico_de_mensagem)
    w1.adicionar_mensagem(numero="5511932780323", mensagem=reposta_da_llm, tipo="bot", timestamp=datetime.now())
    #ev1.enviar_mensagem("5511932780323", "Olá kkkkkkk")

    converter_texto_em_audio(reposta_da_llm)
    ev1.enviar_audio("5511932780323", "output.ogg")
    return jsonify({"status": "success", "data": dados}), 200





if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)



