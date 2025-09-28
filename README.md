# SEO Keyword Research AI Agent

This is a **FastAPI-based AI Agent** that takes a **seed keyword** and suggests up to **50 related keyword candidates**, sorted by **low competition** and **high search volume**. It can be integrated with **n8n** for workflow automation and stores results in **Google Sheets**.

---

## 🚀 Features
- Input: 1 seed keyword (e.g., `"global internship"`)
- Fetches related keywords from **SerpApi Google Autocomplete**
- Ranks by **low competition** and **high search volume**
- Returns top 50 keywords in JSON format
- Mock fallback included if API key is missing

---

## ⚙️ Setup Instructions

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/yourusername/seo-agent.git
cd seo-agent
```

### 2️⃣ Install Dependencies
```bash
pip install -r requirements.txt
```

### 3️⃣ Configure Environment Variables
- Create a `.env` file in the root directory:
```env
SERPAPI_KEY=your_serpapi_key_here
```

### 4️⃣ Run FastAPI Server
```bash
uvicorn main:app --host 0.0.0.0 --port 8000
```
- Your API endpoint will be available at:
```
http://localhost:8000/keywords?seed=<your_keyword>
```

---

## 🛠 n8n Workflow Integration

### 1️⃣ Import Workflow
- Open **n8n** and go to `Workflows → Import from file`
- Import the file: **`Keyword Automation with FastAPI.json`**

### 2️⃣ Configure Nodes

#### Webhook Trigger
- Triggered when a seed keyword is submitted

#### HTTP Request Node (`Fetch Keywords from FastAPI`)
- Set the URL to your FastAPI endpoint:
```
http://localhost:8000/keywords?seed={{ $json["seed"] }}
```
- Method: `GET`

#### Function Node (`Flatten Keyword Results`)
- Converts JSON array into individual items for Google Sheets

#### Google Sheets Node (`Append Keywords to Sheet`)
- **Operation:** Append
- **Sheet ID:** Set to your Google Sheet
- **Credentials:** Use your Google Sheets OAuth2 credentials
- **Value Input Mode:** RAW

---

### 3️⃣ Test Workflow
1. Start the **n8n workflow**
2. Send a request to the webhook (seed keyword)
3. Check **Google Sheet** for top 50 keyword suggestions

---

## 📄 Output Example
```json
{
  "seed": "global internship",
  "count": 50,
  "keywords": [
    {"keyword": "global internship abroad", "volume": 7000, "competition": 0.2},
    {"keyword": "global internship 2025 opportunities", "volume": 8000, "competition": 0.4},
    ...
  ]
}
```

---

## ✅ Notes
- Make sure **n8n** can access the FastAPI server (use LAN IP if testing across devices).
- Google Sheets OAuth2 credentials must have write access to the target sheet.
- Workflow is fully automated: seed keyword → fetch → flatten → append to sheet.