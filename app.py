from flask import Flask, render_template
from data_analyst_content import PROFILE, SKILLS, PROJECTS
import os

app = Flask(__name__)

# Configuração simples para servir arquivos estáticos de um diretório específico,
# se você precisar de imagens estáticas no futuro (além do template).
# app.static_folder = 'static' 
# Se for usar, crie a pasta 'static'

@app.route("/")
def index():
    """Rota principal que renderiza o portfólio."""
    return render_template(
        "index.html",
        profile=PROFILE,
        skills=SKILLS,
        projects=PROJECTS
    )

if __name__ == "__main__":
    # Comando para iniciar o servidor: python app.py
    # Para desenvolvimento, use: app.run(debug=True)
    print("Iniciando o servidor Flask em http://127.0.0.1:5000/")
    app.run(debug=True)