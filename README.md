# AI-Powered Pharmacovigilance via Literature Monitoring

An intelligent full-stack application that automates the extraction of Adverse Event Report (AER) data from pharmaceutical literature using advanced NLP techniques.

## Overview

This project leverages **Python NLP pipelines**, **BioBERT**, and **Large Language Models** to extract structured clinical data from unstructured pharmaceutical documents, making regulatory compliance and pharmacovigilance processes more efficient.

---

## ✨ Features

- **Multi-format Input**: Accepts PDF, image, plain text, or JSON documents
- **Advanced NLP Extraction**: Uses **SciSpacy** + **BioBERT** for biomedical entity recognition
- **Regulatory-Ready Output**: Generates structured JSON compliant with regulatory standards
- **AI-Powered Narratives**: Creates clinical narratives using **Claude Sonnet LLM**
- **Modern Web Interface**: Intuitive React frontend with file upload and real-time processing
- **RESTful API**: Built with **FastAPI** for easy integration
- **Security & Scale**: CORS-enabled, HTTPS-ready (Nginx), fully containerized
- **Cloud-Ready**: Deploy to **AWS EC2** or **EKS** with Docker

---

## 🛠 Tech Stack

| Component | Technology |
|-----------|------------|
| **Backend** | Python, FastAPI, SciSpacy, BioBERT, Claude API |
| **Frontend** | React 18.2, Axios, Tailwind CSS |
| **Infrastructure** | Docker, Docker Compose, Nginx |
| **Deployment** | AWS EC2/EKS |

---

## 📁 Project Structure

```
Pharmacovigiliance-web-application-project/
├── application/              # Application logic
├── backend/                  # FastAPI backend (65.5%)
│   ├── app/
│   │   ├── main.py
│   │   ├── routes.py
│   │   ├── services/
│   │   │   ├── extraction.py
│   │   │   ├── narrative.py
│   │   │   └── utils.py
│   │   ├── models/
│   │   │   └── aer_schema.py
│   │   └── nlp/
│   │       └── bio_ner.py
│   ├── Dockerfile
│   └── requirements.txt
├── public/                   # Static assets
├── src/                      # React frontend (31.1%)
│   ├── components/
│   │   └── UploadForm.js
│   ├── index.js
│   ├── App.js
│   └── index.css
├── nginx/                    # Nginx configuration
│   └── default.conf
├── docker-compose.yml
├── package.json
├── Dockerfile
└── README.md
```

---

## 🚀 Getting Started

### Prerequisites
- Docker & Docker Compose (recommended)
- OR: Python 3.9+, Node.js 16+, npm

### Option 1: Docker (Recommended)

```bash
# Clone the repository
git clone https://github.com/iam-mukeshvenkatesh/Pharmacovigiliance-web-application-project.git
cd Pharmacovigiliance-web-application-project

# Start the application
docker-compose up --build
```

The application will be available at:
- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs

### Option 2: Local Development

#### Backend Setup
```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

#### Frontend Setup
```bash
npm install
npm start
```

---

## 📖 API Documentation

### Key Endpoints

#### Upload & Extract
```http
POST /api/extract
Content-Type: multipart/form-data

Parameters:
- file: Document (PDF, image, text, JSON)
- document_type: "pdf" | "image" | "text" | "json"
```

#### Generate Narrative
```http
POST /api/narrative
Content-Type: application/json

Body:
{
  "patient_info": {...},
  "drug_info": {...},
  "event_info": {...}
}
```

**Full API docs available at**: http://localhost:8000/docs (Swagger UI)

---

## 🔧 Configuration

### Environment Variables

Create a `.env` file in the root directory:

```env
# Backend
CLAUDE_API_KEY=your_anthropic_api_key
DATABASE_URL=your_database_url
CORS_ORIGINS=http://localhost:3000

# Frontend
REACT_APP_API_URL=http://localhost:8000
```

### Nginx Configuration

Edit `nginx/default.conf` for custom domain and SSL settings.

---

## 📊 Data Format

### Input Document Format
Supports multiple formats with automatic detection:
- **PDF**: Standard pharmaceutical documents
- **Images**: Scanned documents (OCR-ready)
- **JSON**: Pre-structured data
- **Plain Text**: Narrative format

### Output Schema (Regulatory-Ready)
```json
{
  "case_id": "string",
  "patient": {
    "age": "number",
    "gender": "string",
    "medical_history": ["string"]
  },
  "drugs": [
    {
      "name": "string",
      "route": "string",
      "dose": "string",
      "frequency": "string"
    }
  ],
  "adverse_events": [
    {
      "event": "string",
      "severity": "string",
      "onset_date": "string",
      "outcome": "string"
    }
  ],
  "narrative": "string"
}
```

---

## 🧪 Testing

```bash
# Backend tests
cd backend
pytest

# Frontend tests
npm test
```

---

## 📈 Performance & Scalability

- **Processing Time**: ~2-5 seconds per document
- **Concurrent Users**: Supports horizontal scaling via EKS
- **Database**: PostgreSQL (configurable)
- **Caching**: Redis-ready for session management

---

## 🔒 Security Features

- ✅ CORS protection
- ✅ HTTPS/SSL ready (Nginx)
- ✅ Environment variable-based secrets management
- ✅ Input validation on all endpoints
- ✅ Rate limiting ready

---

## 🤝 Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## 📝 License

This project is licensed under the **MIT License** - see the [LICENSE](LICENSE) file for details.

---

## 👨‍💻 Author

**Mukesh Venkatesh**
- GitHub: [@iam-mukeshvenkatesh](https://github.com/iam-mukeshvenkatesh)

---

## 📞 Support & Issues

Found a bug or have a suggestion? [Open an issue](https://github.com/iam-mukeshvenkatesh/Pharmacovigiliance-web-application-project/issues)

---

## 🙏 Acknowledgments

- **SciSpacy** - Biomedical NLP
- **BioBERT** - Domain-specific transformers
- **FastAPI** - Modern Python web framework
- **React** - UI library
- **Anthropic Claude** - LLM for narrative generation

---

## 📚 References

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [React Documentation](https://react.dev/)
- [SciSpacy Guide](https://allenai.github.io/scispacy/)
- [BioBERT Paper](https://arxiv.org/abs/1901.08746)

