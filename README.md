# 🧠 String Query API

A modular FastAPI project that interprets natural language queries into structured filters and retrieves matching strings.
It demonstrates modern Python API design — including modular architecture, pydantic modeling, and utility-based parsing logic.

## 🧩 Key Features

✅ FastAPI Framework – lightning-fast performance with built-in Swagger docs
🧠 Natural Language Query Parser – interprets everyday English queries
🧪 Strict Data Models – responses validated by Pydantic
🔍 Filter Engine – applies multiple filters dynamically
📂 Modular Codebase – with separate files for models, utilities, and routes
💬 Descriptive Error Handling – returns structured error messages


## ⚙️ Installation
1️⃣ Clone the Repository
```bash
git clone https://github.com/yourusername/string-query-api.git
cd string-query-api
```
2️⃣ Set Up a Virtual Environment
```bash
python -m venv venv
source venv/bin/activate   # On Windows: venv\Scripts\activate
```
3️⃣ Install Dependencies
```bash
pip install -r requirements.txt
```
🚀 Running the API

Start the development server with:
```bash
uvicorn app:app --reload
```

Then open your browser at:
👉 http://127.0.0.1:8000/docs

### Access Endpoints

| Method   | Endpoint                              | Description                              |
| -------- | ------------------------------------- | ---------------------------------------- |
| `POST`   | `/strings`                            | Analyze and store a string               |
| `GET`    | `/strings/{string_value}`             | Retrieve a specific analyzed string      |
| `GET`    | `/strings`                            | List all strings with optional filters   |
| `GET`    | `/strings/filter-by-natural-language` | Parse and apply natural language filters |
| `DELETE` | `/strings/{string_value}`             | Delete a specific analyzed string        |
