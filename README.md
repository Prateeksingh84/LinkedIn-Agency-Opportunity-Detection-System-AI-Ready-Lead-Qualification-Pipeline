<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:2563EB,100:7C3AED&height=200&section=header&text=Agency%20Opportunity%20Detection&fontSize=38&fontAlignY=35&fontColor=ffffff&desc=AI-Ready%20Lead%20Qualification%20Pipeline&descAlignY=55&descSize=18&animation=fadeIn" width="100%" />

<a href="https://github.com/Prateeksingh84/LinkedIn-Agency-Opportunity-Detection-System-AI-Ready-Lead-Qualification-Pipeline">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&size=24&duration=3000&pause=800&color=2563EB&center=true&vCenter=true&multiline=true&repeat=true&width=800&height=90&lines=Detecting+buying-intent+posts+from+LinkedIn-style+data...;Scoring+leads+with+engagement+%2B+firmographic+signals...;Qualifying+%E2%86%92+HIGH_PRIORITY+%2F+QUALIFIED+%2F+UNQUALIFIED;Exporting+clean+CSV+%2F+JSON+for+your+CRM+or+dashboard." alt="Typing SVG" />
</a>

<br/>

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Engine-150458?style=for-the-badge&logo=pandas&logoColor=white)
![Pytest](https://img.shields.io/badge/Tested%20with-Pytest-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-Ready-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

![Repo Size](https://img.shields.io/github/repo-size/Prateeksingh84/LinkedIn-Agency-Opportunity-Detection-System-AI-Ready-Lead-Qualification-Pipeline?style=flat-square&color=blueviolet)
![Last Commit](https://img.shields.io/github/last-commit/Prateeksingh84/LinkedIn-Agency-Opportunity-Detection-System-AI-Ready-Lead-Qualification-Pipeline?style=flat-square&color=orange)
![Stars](https://img.shields.io/github/stars/Prateeksingh84/LinkedIn-Agency-Opportunity-Detection-System-AI-Ready-Lead-Qualification-Pipeline?style=flat-square&color=yellow)
![Issues](https://img.shields.io/github/issues/Prateeksingh84/LinkedIn-Agency-Opportunity-Detection-System-AI-Ready-Lead-Qualification-Pipeline?style=flat-square&color=red)

</div>

---

## 🚀 Project Overview

A production-ready Python pipeline that detects **agency, marketing, branding, and lead-generation opportunities** from LinkedIn-style posts or simulated datasets.

The system identifies buying-intent posts, scores opportunities using engagement and firmographic signals, qualifies leads, exports results to CSV/JSON, and provides notification stubs for Slack and Email.

> ✅ Designed for **safe and compliant usage** — exported datasets, approved APIs, or simulation mode only. **No private LinkedIn scraping.**

Businesses and agencies often miss high-value opportunities hidden inside posts such as:

> 💬 *"Looking for a marketing agency"*
> 💬 *"Need branding help"*
> 💬 *"RFP open for performance marketing"*
> 💬 *"Need a creative partner"*
> 💬 *"Looking for a growth agency"*

This project automates detection and qualification of such signals using a rule-based, AI-ready scoring pipeline.

---

## 🧠 How It Works

<div align="center">

```mermaid
flowchart TD
    A[📥 Input Posts] --> B[🔄 Data Loader]
    B --> C[🔍 Keyword Detection]
    C --> D[📊 Lead Scoring Engine]
    D --> E[✅ Lead Qualification]
    E --> F[📁 CSV / JSON Export]
    F --> G[🔔 Optional Notifications]

    style A fill:#2563EB,color:#fff
    style B fill:#3B82F6,color:#fff
    style C fill:#7C3AED,color:#fff
    style D fill:#9333EA,color:#fff
    style E fill:#DB2777,color:#fff
    style F fill:#059669,color:#fff
    style G fill:#F59E0B,color:#fff
```

</div>

---

## 🎯 Key Features

| | Feature |
|---|---|
| 🎯 | Detects agency/marketing/branding buying intent from LinkedIn-style posts |
| 🧮 | Scores leads using intent keywords, engagement, company size, revenue, title & recency |
| 🏷️ | Classifies leads into `HIGH_PRIORITY`, `QUALIFIED`, `UNQUALIFIED` |
| 🧪 | Supports simulation mode for local testing |
| 📄 | Supports CSV input mode |
| 💾 | Exports results to CSV & JSON |
| 🔔 | Slack + Email notification stubs |
| 🏗️ | Production-style project structure |
| 🐳 | Docker support |
| ✅ | Pytest-based test suite |
| 🔐 | Environment-based configuration via `.env` |

---

## 📁 Project Structure

```text
.
├── data/
│   └── simulated_posts.csv
├── outputs/
│   └── .gitkeep
├── src/
│   ├── main.py
│   └── linkedin_opportunity_detection/
│       ├── __init__.py
│       ├── cli.py
│       ├── config.py
│       ├── data_loader.py
│       ├── exceptions.py
│       ├── exporters.py
│       ├── logger.py
│       ├── models.py
│       ├── notifier.py
│       ├── pipeline.py
│       └── qualifier.py
├── tests/
│   ├── test_exporters.py
│   ├── test_pipeline.py
│   └── test_qualifier.py
├── .dockerignore
├── .env.example
├── .gitignore
├── Dockerfile
├── Makefile
├── pyproject.toml
├── README.md
└── requirements.txt
```

---

## 🛠 Tech Stack

<div align="center">

![Python](https://img.shields.io/badge/-Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/-Pandas-150458?style=flat-square&logo=pandas&logoColor=white)
![Pytest](https://img.shields.io/badge/-Pytest-0A9EDC?style=flat-square&logo=pytest&logoColor=white)
![Dotenv](https://img.shields.io/badge/-python--dotenv-ECD53F?style=flat-square&logo=python&logoColor=black)
![Requests](https://img.shields.io/badge/-Requests-000000?style=flat-square&logo=python&logoColor=white)
![Docker](https://img.shields.io/badge/-Docker-2496ED?style=flat-square&logo=docker&logoColor=white)

</div>

---

## 📦 Installation

**1. Clone the repository**
```bash
git clone https://github.com/Prateeksingh84/LinkedIn-Agency-Opportunity-Detection-System-AI-Ready-Lead-Qualification-Pipeline.git
```

**2. Move into the project folder**
```bash
cd LinkedIn-Agency-Opportunity-Detection-System-AI-Ready-Lead-Qualification-Pipeline
```

**3. Create a virtual environment**
```bash
python -m venv .venv
```

**4. Activate the virtual environment**

Windows PowerShell:
```powershell
.venv\Scripts\activate
```

macOS/Linux:
```bash
source .venv/bin/activate
```

**5. Install dependencies**
```bash
pip install -r requirements.txt
```

---

## ⚙️ Environment Variables

Create a `.env` file by copying `.env.example`.

Windows PowerShell:
```powershell
copy .env.example .env
```

macOS/Linux:
```bash
cp .env.example .env
```

Example `.env` file:

```env
LINKEDIN_ACCESS_TOKEN=

SLACK_WEBHOOK_URL=

SMTP_HOST=
SMTP_PORT=587
SMTP_USER=
SMTP_PASS=
NOTIFICATION_EMAIL=

HIGH_PRIORITY_THRESHOLD=70
QUALIFIED_THRESHOLD=40

LOG_LEVEL=INFO
OUTPUT_DIR=outputs
```

---

## ▶️ Running the Project

**Run in simulation mode** (no input file needed)
```bash
python src/main.py
```

**Run with CSV input**
```bash
python src/main.py --input data/simulated_posts.csv
```

**Run with custom output folder**
```bash
python src/main.py --input data/simulated_posts.csv --output outputs
```

**Run with notifications enabled**
```bash
python src/main.py --notify
```
> Notifications are skipped safely if Slack or SMTP credentials are not configured.

---

## 📊 Output Files

After running the pipeline:

```text
outputs/sample_output.csv
outputs/sample_output.json
```

- 📈 The **CSV** can be opened in Excel, Google Sheets, or Pandas.
- 🔌 The **JSON** can feed APIs, dashboards, CRMs, or downstream automation.

---

## 🧪 Running Tests

```bash
pytest -v
```

Expected result:

```text
tests/test_exporters.py::test_export_opportunities PASSED
tests/test_pipeline.py::test_pipeline_simulation_exports_files PASSED
tests/test_qualifier.py::test_high_priority_agency_intent_post PASSED
tests/test_qualifier.py::test_unqualified_job_post PASSED
tests/test_qualifier.py::test_negative_agency_self_promotion PASSED
```

---

## 🐳 Docker Usage

**Build Docker image**
```bash
docker build -t linkedin-opportunity-detector .
```

**Run Docker container**

Windows PowerShell:
```powershell
docker run --rm -v ${PWD}/outputs:/app/outputs linkedin-opportunity-detector
```

macOS/Linux:
```bash
docker run --rm -v $(pwd)/outputs:/app/outputs linkedin-opportunity-detector
```

---

## 🧮 Lead Scoring Logic

<div align="center">

| Signal | Description | Max Score |
|---|---|---|
| 🎯 Intent Keywords | Detects agency/marketing buying intent | **45** |
| 📣 Engagement | Likes + comments + shares | **20** |
| 🏢 Company Size | Employee count signal | **10** |
| 💰 Revenue | Revenue estimate signal | **8** |
| 👔 Decision-Maker Title | Founder, CEO, CMO, Marketing Head, etc. | **10** |
| ⏱️ Recency | Newer posts receive higher score | **7** |
| 🚫 Negative Keywords | Filters hiring, self-promotion, agency posts | **-30** |

</div>

### ✅ Lead Classification

<div align="center">

| Score | Classification |
|---|---|
| 🟢 `>= 70` | **HIGH_PRIORITY** |
| 🟡 `>= 40` | **QUALIFIED** |
| 🔴 `< 40` | **UNQUALIFIED** |

</div>

> A post must have buying-intent keywords **and** must not contain strong negative signals to be qualified.

---

## 🔍 Example Detected Opportunity

```json
{
  "post_id": "sim-001",
  "author_name": "Aarav Mehta",
  "author_title": "Founder",
  "company_name": "FinGrowth Labs",
  "matched_keywords": "looking for agency, performance marketing",
  "score": 91,
  "priority": "HIGH_PRIORITY",
  "qualified": true,
  "reason": "Detected buying intent via ['looking for agency', 'performance marketing']."
}
```

---

## 🧩 Main Modules

<details>
<summary><strong>📄 data_loader.py</strong></summary>
<br/>
Loads posts from CSV or fallback simulation mode.
</details>

<details>
<summary><strong>🧮 qualifier.py</strong></summary>
<br/>
Contains the core scoring and lead qualification logic.
</details>

<details>
<summary><strong>🏗️ models.py</strong></summary>
<br/>
Defines typed models for posts and lead opportunities.
</details>

<details>
<summary><strong>⚙️ pipeline.py</strong></summary>
<br/>
Runs the complete opportunity detection workflow.
</details>

<details>
<summary><strong>💾 exporters.py</strong></summary>
<br/>
Exports qualified and unqualified opportunities to CSV and JSON.
</details>

<details>
<summary><strong>🔔 notifier.py</strong></summary>
<br/>
Provides Slack and Email notification stubs for high-priority leads.
</details>

<details>
<summary><strong>💻 cli.py</strong></summary>
<br/>
Provides command-line support for running the project.
</details>

---

## 📥 CSV Input Format

The input CSV should contain the following columns:

```text
post_id,author_name,author_title,company_name,text,likes,comments,shares,employee_count,revenue_million_usd,posted_at,post_url
```

Example:
```text
sim-001,Aarav Mehta,Founder,FinGrowth Labs,"We are looking for agency support for performance marketing.",220,45,18,85,7.5,2026-06-29,https://linkedin.com/feed/update/sim-001
```

---

## 🧠 AI-Ready Future Enhancements

- 🤖 LLM-based lead explanation
- ✉️ AI-generated outreach message
- 🔗 CRM integration (HubSpot / Zoho / Salesforce)
- 📊 Google Sheets export
- ⚡ FastAPI dashboard
- 📈 Streamlit dashboard
- 🧠 Vector database memory for lead deduplication
- 🔍 RAG-based company enrichment
- 🚨 Real-time opportunity alerts
- 🔌 LinkedIn official API integration

---

## 🔐 Compliance Note

This project **does not include unauthorized scraping logic.**

Recommended data sources:
- ✅ Official APIs
- ✅ Exported LinkedIn data
- ✅ Public datasets
- ✅ Approved internal datasets
- ✅ Simulated datasets

⚠️ Avoid collecting private user data or bypassing platform restrictions.

---

## 🧪 Sample Commands

```bash
# Install
pip install -r requirements.txt

# Run
python src/main.py

# Run with CSV
python src/main.py --input data/simulated_posts.csv

# Run tests
pytest -v

# Docker build
docker build -t linkedin-opportunity-detector .

# Docker run
docker run --rm -v ${PWD}/outputs:/app/outputs linkedin-opportunity-detector
```

---

<div align="center">

## 👨‍💻 Author

**Prateek Singh**

[![GitHub](https://img.shields.io/badge/GitHub-Prateeksingh84-181717?style=for-the-badge&logo=github)](https://github.com/Prateeksingh84)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-prateeksingh05-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/prateeksingh05)

---

### 📄 License

This project is licensed under the **MIT License**.

---

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&size=18&duration=2500&pause=1000&color=7C3AED&center=true&vCenter=true&width=700&lines=Detect+high-intent+agency+%26+marketing+opportunities;from+LinkedIn-style+posts+with+an+AI-ready+pipeline.+%E2%9C%A8" alt="Tagline Typing SVG" />

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:7C3AED,100:2563EB&height=100&section=footer" width="100%" />

</div>