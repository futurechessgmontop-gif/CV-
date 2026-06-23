# Bolds AI: Neural Talent Intelligence Engine v16.0

![Build Status](https://img.shields.io/badge/Build-Success-success) ![Python](https://img.shields.io/badge/Python-3.10%2B-blue) ![Neural Engine](https://img.shields.io/badge/Engine-IntelligenceCore--v11-blueviolet)

Bolds AI is an industrial-grade **Semantic Talent Intelligence Engine** built to bridge the gap between technical resumes and high-complexity job descriptions. Utilizing a custom-trained neural backbone and real-time market validation (Strategy B), the system performs deep linguistic analysis rather than simple keyword matching.

## Core Intelligence Modules

### 1. IntelligenceEngine (Neural Core)
- **Semantic Comparison**: Uses vector-space modeling to measure the distance between candidate experience and JD requirements.
- **Technical Depth Multiplier**: A proprietary heuristic layer that identifies 'surgical' technical keywords (e.g., *Architected*, *Optimized*, *Distributed*) to weight senior-level experience.

### 2. Strategy B: Market Intelligence Layer
- **Real-Time Context Ingest**: Multi-threaded scraping layer via DuckDuckGo Search (DDGS) to validate company pedigree.
- **Saturation Analysis**: Evaluates if projects are unique engineering feats or common tutorial clones.

### 3. Production Infrastructure
- **Session-Isolated Workspaces**: Secure, UUID-based environments for concurrent PDF processing.
- **Fitz Engine**: High-fidelity PDF extraction optimized for multi-column resume layouts.

## Repository Structure

```bash
└── app.py              # Flask Production Gateway & Orchestration
└── neural_backbone.py  # Custom Neural Architecture (Bi-LSTM + Attention)
└── templates/
    └── index.html      # High-Fidelity Glassmorphism Dashboard
└── requirements.txt    # Production Dependency Graph
└── README.md           # Technical Specification & Documentation
```

## Technical Stack

- **AI Framework**: PyTorch (Neural Inference)
- **Web Layer**: Flask (Production-grade multi-threaded server)
- **Linguistics**: BeautifulSoup4 & Custom NLP Regex
- **PDF Parsing**: PyMuPDF (Fitz Engine)
- **Market Validation**: DuckDuckGo Search API (DDGS)

## Deployment & Local Setup

1. **Clone the repository**:
   ```bash
   git clone https://github.com/Boldstudent1313/CV-Analyzer.git
   ```
2. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
3. **Initialize Engine**:
   ```bash
   python app.py
   ```

---
*Developed for high-density recruitment environments requiring precision semantic mapping.*