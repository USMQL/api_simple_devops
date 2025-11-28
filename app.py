from flask import Flask
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route('/')
def hello():
    return '{"mensaje": "Hola Profe, esta es la respuesta de mi API"}'

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)