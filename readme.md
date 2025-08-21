# AI-Powered Pharmacovigilance via Literature Monitoring

This full-stack application automates the extraction of Adverse Event Report (AER) data from pharmaceutical literature using Python NLP pipelines and generates structured case data and generates the narratives using an AWS-hosted LLM (Claude Sonnet via Bedrock).

---

## Features

- Accepts input in **PDF**, **image**, **plain text**, or **JSON**
- Extracts patient, drug, and event info using **SciSpacy** + **BioBERT**
- Outputs structured **regulatory-ready JSON**
- Generates **narratives** from extracted data via **LLM (Claude Sonnet)**
- Modern web frontend with file upload + narrative generation
- RESTful API built in **FastAPI**
- CORS-enabled and HTTPS-ready (via Nginx)
- Dockerized, deployable to **AWS EC2** or **EKS**


App runs at: http://localhost:3000
Backend runs at: http://localhost:8000

## Project Structure

pharma-pv/
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── routes.py
│   │   ├── services/
│   │   │   ├── extraction.py
│   │   │   ├── narrative.py
│   │   │   ├── utils.py
│   │   ├── models/
│   │   │   └── aer_schema.py
│   │   └── nlp/
│   │       └── bio_ner.py
│   ├── Dockerfile
│   └── requirements.txt
├── frontend/
│   ├── public/
|   |   |── index.html
│   ├── src/
│   │   |──components/
│   │   │  ├──Uploadform.js
│   │   ├──index.css
│   │   ├──index.js
|   │   ├──app.js
│   ├── nginx/
│   │   ├── default.conf
│   ├── Dockerfile
│   └── package.json
│   ├──postcss.config.js
│   |──tailwind.config.js
├── docker-compose.yml
└── readme.md

## How to Run

- Backend (FastAPI): `uvicorn main:app --reload`
- Frontend (React): `npm start`
- Or use Docker: `docker-compose up --build`
