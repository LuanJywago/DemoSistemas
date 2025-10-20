from flask import Flask

app = Flask(__name__)

@app.route('/')
def hello():
    return "Olá, turma de Desenvolvimento de Sistemas do Professor Lim-Apo. Nossa pipeline funcionou!"

if __name__ == '__main__':
    app.run(debug=True)