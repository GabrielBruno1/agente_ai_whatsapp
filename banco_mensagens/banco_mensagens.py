import psycopg2




class ChatWhatsapp:
    def __init__(self):
        
        self.__conexao = psycopg2.connect(host="postgres", port="5432", user="postgres", password="123", database="chat_whatsapp")
        self.__banco = self.__conexao.cursor()



    def historico(self, numero):
        self.__banco.execute("SELECT * FROM mensagens WHERE numero = %s LIMIT 50;", (numero,))
        historico_de_mensagens = self.__banco.fetchall()
        return historico_de_mensagens
    
    def adicionar_mensagem(self, numero, tipo, mensagem, timestamp):
        self.__banco.execute("INSERT INTO mensagens(numero, tipo, mensagem, timestamp) VALUES (%s, %s, %s, %s)",
    (numero, tipo, mensagem, timestamp))
        self.__conexao.commit()  # <-- aqui o commit, deve dar commit para que seja executado o comando, é obrigatório para gravações (INSERT, UPDATE, DELETE), para garantir que as mudanças sejam salvas no banco.


    
