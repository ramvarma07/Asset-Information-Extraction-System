# Asset-Information-Extraction-System
“AI-powered asset information extraction (assessment)”.
# Asset Information Extraction System

This project is an **AI-powered system** that extracts structured product metadata given a product’s model number and asset classification name.  
It was built as part of an **AI/ML Engineer Assessment** for Redpluto Analytics.

---

## 📍 Objective
Design and implement a minimal system that:
- Accepts asset input (model number + classification).
- Performs a web search for product details.
- Uses a Large Language Model (LLM) to extract structured metadata.
- Implements retries and a fallback response if extraction fails.

---

## ✅ Features
- JSON input and output
- Mock search + mock LLM (safe to run without API keys)
- Retry and fallback mechanism
- Logging of attempts and errors
- Extendable to **real APIs** (SerpAPI, OpenAI GPT/Gemini)

---

## 📂 Project Structure

---

## ⚡ Quick Start

### 1. Clone the repo
```bash
git clone https://github.com/<your-username>/asset-information-extraction.git
cd asset-information-extraction
python -m venv venv
# Activate:
# Mac/Linux
source venv/bin/activate
# Windows
venv\Scripts\activate
pip install -r requirements.txt
python main.py --input input.json
{
  "asset_classification": "Marine Generator",
  "manufacturer": "Cummins",
  "model_number": "MRN85HD",
  "product_line": "Onan",
  "summary": "The Cummins MRN85HD is a Marine Generator used for marine applications."
}
{
  "model_number": "MRN85HD",
  "asset_classification_name": "Generator (Marine)",
  "manufacturer": "",
  "asset_classification_guid2": ""
}
{
  "asset_classification": "Marine Generator",
  "manufacturer": "Cummins",
  "model_number": "MRN85HD",
  "product_line": "Onan",
  "summary": "The Cummins MRN85HD is a Marine Generator used for marine applications."
}
{
  "asset_classification": "Generator Emissions/UREA/DPF Systems",
  "model_number": "<original_input>",
  "manufacturer": "",
  "product_line": "",
  "summary": ""
}
export OPENAI_API_KEY="your-key"
export SERPAPI_API_KEY="your-key"
pytest -q
