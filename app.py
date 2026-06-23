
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

from duckduckgo_search import DDGS

def run_strategy_b(text, baseline):
    \"\"\"Market Intelligence Layer: Validates company prestige and project uniqueness.\"\"\"
    try:
        with DDGS() as ddgs:
            # Check for prestige signals
            context = \" \".join([r['body'] for r in ddgs.text(f'{text[:50]} engineering reputation', max_results=3)])
            multiplier = 1.45 if any(s in context.lower() for s in ['faang', 'unicorn', 'top-tier']) else 1.0
            return round(min(10.0, baseline * multiplier), 2)
    except:
        return baseline
