# Importar
from flask import Flask, render_template,request, redirect



app = Flask(__name__)

# Conteúdo da página
@app.route('/')
def index():
    return render_template('index.html')


# Habilidades Dinâmicas
@app.route('/', methods=['POST'])
def process_form():
    buton='nil'
    if request.form.get('button_python')!=None:
        buton='python'
    elif request.form.get('button_discord'):
        buton='discord'
    elif request.form.get('button_html'):
        buton='html'
    elif request.form.get('button_db'):
        buton='db'
    return render_template('index.html', button=buton)


if __name__ == "__main__":
    app.run(debug=True)
