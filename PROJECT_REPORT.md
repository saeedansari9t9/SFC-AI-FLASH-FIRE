# TalkToText Pro — Project Report (Aligned to SRS Deliverables)

> This report maps 1:1 with the **Project Deliverables** list in the SRS and documents what has been built.

---

## 1) Problem Definition
Manual note‑taking during online meetings leads to missed information, inconsistency, and poor follow‑up. Teams need an automated way to **convert speech into structured, actionable meeting notes**, supporting multiple languages and easy sharing.

---

## 2) Design Specifications
### 2.1 High‑Level Architecture
- **Frontend (Flask + Jinja)**: forms for upload/URL, language selection, progress UI, notes view, history.
- **Backend (Flask)**: routes for auth, upload/pipeline, notes, downloads, sharing, history.
- **AI Services (OpenAI)**: Whisper/gpt‑4o‑mini for transcription; GPT‑4o for cleanup, translation, and notes.
- **Data Store (MongoDB)**: users & meetings; stores raw/optimized transcripts and notes per language.
- **Background Worker (in‑process thread)**: runs the pipeline and exposes progress via `/status/<job_id>`.
- **Email (SMTP)**: share notes as PDF.
- **Exports**: PDF (ReportLab/FPDF) and DOCX.

### 2.2 Key Components
- `app.py` (monolith): endpoints, helpers, background jobs, index creation.
- `openai_utils.py`: transcribe / translate / optimize / notes generation (+ smart condense).
- `db_utils.py`: Mongo client, user loader, schema helpers.
- `timing_utils.py`: step timing context for logs.
- Templates: `base.html`, `login.html`, `register.html`, `dashboard.html`, `upload.html`, `processing.html`, `notes.html`, `history.html`.

### 2.3 Data Model (Meetings)
- `selected_source_language`, `detected_source_language`
- `raw_transcript`, `optimized_source`
- `transcript_by_lang` (per target language)
- `notes_by_lang` (per target language)
- `target_languages` (list), `timestamp`, soft‑delete fields

---

## 3) Diagrams (User Flow / Journey)
```mermaid
flowchart TD
    A[User logs in] --> B[Upload file OR paste URL]
    B --> C[Select source language (required)]
    C --> D{Select output languages?}
    D -- none --> E[Default to English]
    D -- one/many --> F[Chosen list]
    E --> G[Start job]
    F --> G[Start job]
    G --> H[Transcribe -> Clean -> Translate -> Notes]
    H --> I[Persist to Mongo]
    I --> J[Redirect to Notes view]
    J --> K{Need export/share?}
    K -- Download --> L[PDF/DOCX]
    K -- Share --> M[Email PDF]
    J --> N[History: search, restore, purge]
```

---

## 4) Detailed Steps to Execute
1. **Install dependencies** (see README “Install”).
2. Create `.env` (Mongo/OpenAI/SMTP; see README).
3. `python app.py` and open `http://127.0.0.1:5000`.
4. **Register** and **Login**.
5. Go to **Upload**:
   - Choose file **or** paste Drive/Dropbox URL.
   - Select **Original Language** (required) and any **Output Languages** (optional; empty → English).
6. Submit → **Processing** page shows progress; once complete, you land on **Notes**.
7. Use language selector (if multiple), **Download** PDF/DOCX, or **Share** via email.
8. Open **History** to search, soft‑delete, restore, or permanently purge items.

---

## 5) Test Data Used in the Project
- Short 30–90 sec audio clips in **English, Urdu, Arabic, Hindi** to validate transcription + multilingual notes.
- Noisy sample (mild background noise) to validate cleanup.
- Long sample (~10–15 min) to validate **condense‑then‑notes** flow and performance logs.
- Edge cases:
  - Missing output languages → **English default**
  - Invalid URLs (bad Drive/Dropbox) → error flash
  - Large file near 50MB → upload size limit handling

> Placeholders: store small `.mp3` samples in a local `samples/` directory for quick testing.

---

## 6) Project Installation Instructions
- See **README.md → Requirements, Install, Environment Variables, Run**.
- Fonts: for Urdu/Arabic PDF, put `DejaVuSans.ttf` or `NotoSans`/`NotoNaskhArabic` in `static/fonts/`.

---

## 7) GitHub Repository (Public Access)
- **URL**: https://github.com/your-username/talktotext-pro  ← *replace with your public repo*
- Include all source code plus this **PROJECT_REPORT.md** and **README.md**.
- Ensure repo visibility is **Public** for evaluation.

### Jupyter / Colab
- Include a minimal notebook (e.g., `notebooks/quick_demo.ipynb`) that shows:
  - Reading an audio file
  - Calling the helper functions (`transcribe_audio`, `optimize_text`, `generate_meeting_notes_smart`)
  - Displaying a short Markdown output
- If using Colab, add a **“Open in Colab”** badge and instructions for API keys.

---

## 8) Link of Published Blog
- **URL**: https://medium.com/@your-handle/talktotext-pro-build-notes  ← *replace with your blog link*
- Suggested outline: problem → design → architecture → key code snippets → results → learnings.

---

## 9) Video Demonstration (MANDATORY)
Record a **2–4 minute** screencast covering:
1. Login → Upload (file + URL demo) → Select languages.
2. Processing → Notes page (language switch).
3. Download PDF/DOCX and **Share** via email.
4. History: search, delete, restore, purge.
- Export as **.mp4** and add it to the repo (or share a public link).

---

## 10) Compliance & Notes
- Documentation is complete and comprehensive, matching SRS deliverables.
- If any AI‑generated images are used in documentation/blog, **cite the tool**.
- Do **not** paste proprietary keys or secrets in the repo.
- Mention that performance, accuracy, and scalability targets are addressed pragmatically:
  - Background jobs & timings; token‑aware condensation; database persistence; simple, responsive UI.

---

## 11) What’s Implemented vs. Deferred
**Implemented (this build)**
- Source language selection (required), optional output languages (default English)
- Upload or URL ingestion (Drive/Dropbox)
- Transcribe → Clean → Translate → Structured notes per language
- Multilingual Notes view + PDF/DOCX export + Email share
- Progress UI + History + Auth + Security basics
- Timing metrics (terminal logs)

**Deferred (nice to have / future)**
- Live streaming mic capture
- Speaker diarization
- Team workspaces and RBAC
- Semantic search analytics and dashboards

---

## 12) Assumptions
- Internet connectivity is available for OpenAI and SMTP.
- Audio is reasonably clear for Whisper to reach acceptable accuracy.
- Evaluators will provide their own SMTP credentials for testing email share.

