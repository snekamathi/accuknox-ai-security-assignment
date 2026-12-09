# AccuKnox – AI Security Engineer Trainee Assessment

**Candidate Name:** Snekamathi  
**Role:** AI Security Engineer Trainee  

This repository contains all source code, SQL schemas, documented assumptions, and written responses for **Assignments 1, 2, and 3**.

---

## Problem Statement – Assignment 1

### 1. API Data Retrieval and Storage (`books_api_to_sqlite.py`)
- **Assumptions:**
  - Used the Open Library Search API (`https://openlibrary.org`) as the external REST API source.
  - Extracted the top 40 book records (`docs[:40]`).
  - Handled missing `author_name` values by defaulting to `"Unknown"` and stored missing `first_publish_year` values as `NULL` (`None`).
  - Used parameterized SQL queries (`?`) to prevent SQL injection while inserting records into `books.db`.

### 2. Data Processing and Visualization (`students_bar_chart.py`)
- **Assumptions:**
  - Created a REST API endpoint via `mockapi.io` containing 50 student records (`Name`, `Marks`).
  - Cleaned extra whitespace in student names using `.str.strip()` before plotting.
  - Calculated the arithmetic mean for the average test score and visualized the scores using a `matplotlib` bar chart.

### 3. CSV Data Import to a Database (`csv_to_sqlite.py`)
- **Assumptions:**
  - Assumed the input CSV file (`users.csv`) contains `name` and `email` columns.
  - Enforced a `UNIQUE` constraint on the `email` column and used `INSERT OR IGNORE` to skip duplicate records on repeated runs.
  - Used a `with sqlite3.connect(...)` context manager so the database closes cleanly after execution.

### 4. Most Complex Python Code Written
- **Link:** [AI Backend Pipeline – CrowdSense AI (`backend/app.py`)](https://github.com/snekamathi/Crowd_Monitoring-Behaviour_Analysis)

### 5. Most Complex Database Code Written
- **Link:** [RBAC & Security Audit Schema (`security_db.sql`)](https://github.com/snekamathi/rbac-audit-db-schema/tree/main)

---

## Problem Statement – Assignment 2

### 1. Self-Rating on LLM, Deep Learning, AI, and ML
*(A = can code independently; B = can code under supervision; C = have little or no understanding)*

- **AI (Artificial Intelligence): B** – I understand core AI concepts and can build AI-powered applications using APIs and Python libraries, referring to documentation for complex architectures.
- **ML (Machine Learning): A** – I can independently handle data preprocessing, feature selection, and train/evaluate standard machine learning models using Python (`pandas`, `scikit-learn`).
- **LLM (Large Language Models): B** – I can integrate LLM APIs, design prompt templates, and build basic input/output checks with reference guides, while advanced fine-tuning requires supervision.
- **Deep Learning: B** – I know neural network fundamentals and have worked with models like YOLOv8 using Python frameworks, though designing custom architectures from scratch requires guidance.

### 2. Key Architectural Components of an LLM-Based Chatbot (High-Level Approach)
1. **User Interface (Frontend):** The chat interface where users enter prompts and view responses.
2. **Backend API & Security Guardrails:** Validates incoming user requests before calling the LLM—blocking prompt injection attempts, masking sensitive PII (emails/phone numbers), and enforcing rate limits.
3. **Conversation Memory:** Stores recent chat turns in a database (such as Redis or SQLite) and sends recent history with each new prompt so the bot maintains context.
4. **Knowledge Retrieval (RAG):** Converts user questions into embeddings, searches a vector database for matching private documents, and attaches that text to the prompt to improve accuracy.
5. **LLM Engine:** The core foundation model (via API or local server) that processes the prompt, chat history, and retrieved context to generate a reply.
6. **Logging & Monitoring:** Tracks latency, token usage, errors, and blocked prompts for debugging and security auditing.

**High-Level Flow:**  
`User Input` → `Security Filter (Injection & PII Check)` → `Orchestrator (Adds Chat History + RAG Context)` → `LLM Inference` → `Response to User`

### 3. Vector Databases & Selection for a Hypothetical Problem
- **What is a Vector Database?**  
  Traditional databases search for exact keyword or value matches in rows and columns. A vector database stores data as numerical lists called **embeddings**, which capture the semantic meaning of text or media, allowing fast similarity searches even when exact words do not match.
- **Hypothetical Problem:**  
  Building an **Internal IT & Security Helpdesk Assistant** for a company with ~5,000 troubleshooting PDFs and security policy guides, enabling employees to ask questions in plain English and quickly find accurate steps.
- **Selected Vector Database:** **ChromaDB**
- **Why ChromaDB:**
  1. **Simple Setup:** Open-source and runs directly within Python without heavy infrastructure overhead.
  2. **Metadata Filtering:** Supports filtering by tags (such as department or OS) before vector search, improving answer relevance.
  3. **Good Performance:** Handles thousands of documents with low latency on standard hardware.
  4. **Data Privacy:** Can be self-hosted locally so sensitive internal documents never leave the company's network.

---

## Problem Statement – Assignment 3

### Project Link
- [CrowdSense AI: Crowd Monitoring & Behavior Analysis](https://github.com/snekamathi/Crowd_Monitoring-Behaviour_Analysis)

### Why It Was Hard (3 Lines)
- Tuning the YOLOv8 and Optical Flow logic to accurately detect sudden panic or rapid motion in dense crowds without triggering false alerts during normal walking was really challenging.
- Keeping real-time video frame processing smooth without heavy lag while simultaneously sending live data to the Next.js dashboard required a lot of optimization.
- Connecting three separate services—the Python AI backend, the Node.js Twilio/email alert server, and the frontend dashboard—and handling their deployment smoothly took a lot of debugging.
