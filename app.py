
import os, re, torch, fitz, json, uuid, requests
from flask import Flask, request, jsonify, render_template, session
from bs4 import BeautifulSoup
from neural_backbone import IntelligenceCore

app = Flask(__name__)
app.secret_key = os.urandom(64)

@app.route('/')
def index(): return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload():
    f = request.files.get('file')
    if not f: return jsonify({'error': 'no file'}), 400
    path = f'/tmp/{uuid.uuid4()}.pdf'
    f.save(path)
    return jsonify({'status': 'synced', 'path': path})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
