# SheLegal AI – Women's Legal Assistance Platform

## About the Project

SheLegal AI is a women-focused legal information platform designed to help women understand their legal rights and access basic information about Indian laws in simple language.

The platform aims to make legal information more accessible through an easy-to-use interface.

## Features

- Ask questions about women's legal rights.
- Get information about Indian laws.
- Search for information on domestic violence.
- Understand workplace sexual harassment rights.
- Learn about marriage and inheritance rights.
- Access basic information about free legal aid.
- View relevant legal information and source links.

## Technologies Used

**Frontend**
- HTML
- CSS
- JavaScript

**Backend**
- Python
- FastAPI

**Data Storage**
- JSON (initial legal knowledge base)

**Testing**
- Python unittest

## Project Structure

```text
SheLegal-AI/
│
├── backend/
│   ├── main.py
│   ├── legal_knowledge.py
│   └── requirements.txt
│
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
│
├── legal_data/
│   └── legal_topics.json
│
├── tests/
│   └── test_legal_knowledge.py
│
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/ThrapthiBK/SheLegal-AI.git
cd SheLegal-AI
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r backend/requirements.txt
```

### 5. Start the backend server

```bash
python -m uvicorn backend.main:app --reload
```

Backend URL: http://127.0.0.1:8000

API documentation: http://127.0.0.1:8000/docs

### 6. Run the frontend

Open `frontend/index.html` using the VS Code Live Server extension.

## Testing

Run the following command from the project root:

```bash
python -m unittest discover -s tests -v
```

## Current Development Status

This project is under active development.

The current version includes a basic keyword-based legal information search system and a frontend interface connected to a FastAPI backend.

Future improvements may include:

- AI-powered legal question answering.
- Kannada language support.
- Improved legal knowledge retrieval.
- Verified official legal references.
- Legal document and complaint draft assistance.
- Legal aid and support resources.

## Disclaimer

SheLegal AI is intended to provide general legal information for educational and awareness purposes only. It does not replace professional legal advice or the services of a qualified lawyer.

Users should consult a qualified legal professional for advice regarding their individual circumstances.

## Author

Developed as an independent project to improve access to legal information for women.
