# Argus, AI Video Intelligence System

> **Watch less. Know more.**  
> Argus is an advanced, production-grade video intelligence application that converts raw, long-form video and audio content (both YouTube URLs and local uploads) into structured, queryable intelligence. 

Argus combines a **multistage audio processing pipeline**, **hybrid local/remote transcription services**, **hierarchical LLM summarization**, and a **retrieval-augmented generation (RAG) conversational agent** wrapped in an elegant, publication-grade editorial Streamlit UI.

Deployment Note: **The deployed Streamlit application is for UI demonstration purposes only. Since the system utilizes a local Whisper model for transcription, you must clone the repository and run it locally to use the full analysis pipeline.**

---

## 🏗️ System Architecture

Argus operates as a linear, unidirectional data pipeline that transforms unstructured media into a structured conversational knowledge base.

```mermaid
flowchart TD
    A[Input: YouTube URL or Audio/Video File] --> B{Source Type}
    B -->|YouTube Link| C[yt-dlp Downloader]
    B -->|Local Upload| D[pydub Audio Converter]
    C --> E[WAV Format: 16kHz, Mono]
    D --> E
    E --> F[Audio Chunking: 10-Minute Blocks]
    F --> G{Language Selected}
    
    G -->|English| H[OpenAI Whisper: Local Model]
    G -->|Hinglish| I[Sarvam AI Translation API: 25s Sub-chunks]
    
    H --> J[Merged Raw Transcript]
    I --> J
    
    J --> K[AI Analytics Engine: Mistral AI]
    J --> L[RAG Knowledge Base Pipeline]
    
    K --> K1[Professional Title Generation]
    K --> K2[Hierarchical Bulleted Summary]
    K --> K3[Action Items: Tasks, Owners, Deadlines]
    K --> K4[Key Decisions & Open Questions]
    
    L --> L1[Recursive Character Splitting: 500-char chunks]
    L1 --> L2[HuggingFace Embeddings: all-MiniLM-L6-v2]
    L2 --> L3[Chroma DB Vector Store]
    L3 --> L4[LangChain LCEL QA Chain]
    
    UI[Editorial Streamlit Dashboard / CLI] -->|Query| L4
    L4 -->|Context-Backed Answer| UI
```

---

## 🛠️ Tech Stack & Key Models

| Layer | Technology / Model | Purpose |
| :--- | :--- | :--- |
| **User Interface** | **Streamlit** (Vanilla CSS) | Premium, distraction-free web dashboard with custom typography and animations. |
| **Audio Processing** | **yt-dlp**, **pydub**, **imageio-ffmpeg** | High-reliability media acquisition, WAV extraction (16kHz mono), and splitting. |
| **Transcription (Local)** | **OpenAI Whisper** (`tiny`/`base`/`small`) | Local speech-to-text processing for standard English media. |
| **Transcription (API)** | **Sarvam AI** (`saaras:v2.5` STT) | Bilingual Hinglish/Hindi speech-to-text with real-time translation to English. |
| **Vector DB** | **Chroma DB** | Persistent, embed-on-the-fly local vector store for semantic context retrieval. |
| **Embeddings** | **HuggingFace** (`all-MiniLM-L6-v2`) | Local, CPU-efficient sentence embeddings (384 dimensions). |
| **LLM Orchestration** | **LangChain** (LCEL, Prompts, Runnables) | Declarative chain construction, modular pipelines, and streaming utilities. |
| **Core Reasoning LLM** | **Mistral AI** (`mistral-small-latest`) | Context extraction, Map-Reduce summarization, and RAG QA. |

---

## 📂 File Structure & Module Analysis

### 1. Root Orchestrators
* **`app.py`**: The Streamlit interface. It implements custom editorial styles, handles upload/input state, coordinates the visual pipeline status, generates stats from the results (word count, action item counts), and hosts the conversational interface with custom bubble rendering.
* **`main.py`**: The Command Line Interface (CLI) application. Replicates the exact pipeline steps and hosts an interactive terminal QA loop.
* **`test.py`**: A lightweight debugging script to run end-to-end pipeline verification on a target YouTube URL without spinning up the UI.

### 2. Core Engines (`core/`)
* **[`transciber.py`](file:///D:/rag_project/core/transciber.py)**: Router for speech-to-text:
  * **Whisper Route**: Loads the selected local Whisper model (`tiny` by default) into memory and runs transcription.
  * **Sarvam Route**: Splits the audio into 25-second pieces (to comply with the 30-second API limit), translates the Hinglish audio to English, and merges the text back.
* **[`summarizer.py`](file:///D:/rag_project/core/summarizer.py)**: Performs Hierarchical Summarization (Map-Reduce pattern). Long transcripts are divided into 3000-character chunks with a 200-character overlap. Each chunk is summarized separately using Mistral, and the combined summaries are synthesized into a final structured executive report.
* **[`extractor.py`](file:///D:/rag_project/core/extractor.py)**: Uses custom LangChain prompts to extract structured metadata from the transcript:
  * *Action Items*: Numbered list containing the task description, owner, and deadline.
  * *Key Decisions*: Critical consensus points made during the video.
  * *Open Questions*: Unresolved questions or topics requiring follow-up.
* **[`vector_store.py`](file:///D:/rag_project/core/vector_store.py)**: Manages vector indexing:
  * Splits transcripts into 500-character documents with a 50-character overlap using a `RecursiveCharacterTextSplitter`.
  * Instantiates `HuggingFaceEmbeddings` (`all-MiniLM-L6-v2`) mapping text to vectors.
  * Builds and persists/loads `Chroma` database files. Automatically purges the directory before building to prevent data pollution between videos.
* **[`rag_engine.py`](file:///D:/rag_project/core/rag_engine.py)**: Creates the LangChain Expression Language (LCEL) chain. Combines similarity retriever (pulls top 4 chunks), formats context, feeds it to Mistral, and instructs the model to answer *only* based on the retrieved context or output a standard fallback sentence if the information is missing.

### 3. Utilities (`utils/`)
* **[`audio_processor.py`](file:///D:/rag_project/utils/audio_processor.py)**: Handles file format cleaning. Fetches files or downloads YouTube links using `yt-dlp`. It converts media to a standardized mono, 16kHz WAV format (optimal for local Whisper and API performance) and chunks it into 10-minute segments to avoid API timeouts and out-of-memory errors on large videos.

---

## ⚙️ Configuration & Installation

### Prerequisites
- **Python 3.10+**
- **FFmpeg**: Handled automatically in python via `imageio-ffmpeg`, but having system-wide FFmpeg is recommended.

### Installation
1. Clone the repository:
   ```bash
   git clone https://github.com/mahek19patel/Argus.git
   cd Argus
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   .venv\Scripts\activate   # On Linux/macOS use: source .venv/bin/activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Create a `.env` file in the root directory:
   ```ini
   MISTRAL_API_KEY=your_mistral_api_key
   SARVAM_API_KEY=your_sarvam_api_key
   WHISPER_MODEL=tiny
   SARVAM_STT_MODEL=saaras:v2.5
   ```

---

## 🚀 How to Run

### 1. Web Application (Streamlit)
To start the beautiful editorial dashboard, run:
```bash
streamlit run app.py
```
Open your browser and navigate to `http://localhost:8501`.

### 2. Command Line Interface (CLI)
To run the analysis directly in your terminal, execute:
```bash
python main.py
```
Follow the prompt prompts to enter a YouTube URL or local file path, select a transcription mode, and chat with the document.

---

## 🛡️ License & Attributions
- Built by **Mahek**.
- Powered by OpenAI Whisper, Sarvam AI, Mistral AI, and LangChain.
