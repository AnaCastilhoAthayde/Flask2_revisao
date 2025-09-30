# inicia o FLASK
nome = input(f"Digite seu nome: ")
idade = int(input("Digite sua idade: "))

def flask():
    from flask import Flask

    app = Flask(__name__)

    @app.route('/') # definindo uma rota
    def home():
        return f'Seja bem vindo {nome},{idade} ao sistema'

    # CALCULADORA
    @app.route('/calculadora/soma/<int:n1>/<int:n2>') # definindo uma rota
    def soma(n1,n2):

        return f'Somando os valores {n1} e {n2} = {n1 + n2}'

    @app.route('/calculadora/divisao/<int:n1>/<int:n2>') # definindo uma rota
    def divisao(n1,n2):

        if n2 == 0:
            return f'Esta invalido'
        else:
            return f'Dividindo os valores {n1} e {n2} = {n1 / n2}'

    @app.route('/calculadora/multiplicacao/<int:n1>/<int:n2>') # definindo uma rota
    def multiplicacao(n1,n2):
        
        return f'Multiplicando os valores {n1} e {n2} = {n1 * n2}'

    @app.route('/calculadora/subtracao/<int:n1>/<int:n2>') # definindo uma rota
    def subtracao(n1,n2):

        return f'Subtraindo os valores {n1} e {n2} = {n1 - n2}'

    # PARA DEIXAR O CÓDIGO RODANDO
    if __name__ == "__main__":
        app.run(debug=True)
flask()