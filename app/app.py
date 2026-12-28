import os

from flask import Flask, jsonify

APP_VERSION = os.environ.get("APP_VERSION", "dev")

app = Flask(__name__)


@app.get("/")
def index():
    return jsonify(service="demo-app", version=APP_VERSION, text='Я новый разработчик и первым делом собираю чей-то релиз, который я сам сделал. Кажется у меня проблемы')


@app.get("/health")
def health():
    return jsonify(status='ok')
