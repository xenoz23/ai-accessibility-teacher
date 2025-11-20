
```markdown
# 🧠 AI Accessibility Teacher
### Making classroom materials accessible for low-vision students using a multi-agent system.

---

## 📌 Overview

Students with low vision often struggle to access classroom materials because most textbooks, worksheets and diagrams are not designed to be accessible. Teachers usually spend a lot of time rewriting every page in simpler language, adding alt text, and recording audio manually.  
This process is slow, tiring, and often causes students to fall behind.

The **AI Accessibility Teacher** solves this problem by automatically converting any PDF or worksheet into:

- simplified, student-friendly text  
- descriptive alt-text for images  
- clear narrated audio  
- cleaner, high-contrast visuals (optional)

This project was built as a capstone for the **Google AI Agents Intensive**, demonstrating practical use of multi-agent systems.

---

## 🧩 Why Agents?

Turning a classroom page into accessible content requires different kinds of intelligence:

- reading and parsing PDF files  
- analyzing diagrams  
- simplifying dense academic text  
- producing audio narration  
- remembering preferences for consistent output  

One large model alone quickly becomes messy.  
A **multi-agent system** keeps everything clean, modular, and easy to extend.

The agents used:

### 🔍 Vision Agent  
Extracts text and counts images from PDFs using PyMuPDF.

### ✏️ Simplification Agent  
Cleans and rewrites content into clearer, simpler language.

### 🔊 Audio Agent  
Generates spoken narration using local TTS engines.

### 🧠 Memory Agent  
Remembers voice speed, style, and user preferences for consistency.

Each agent focuses on one job, and together they create an accessible learning experience for low-vision students.

---

## 🏗️ Architecture

```

PDF → Vision Agent → Simplification Agent → Audio Agent → Output Package
↑
Memory Agent

```

### Flow:
1. User uploads a PDF  
2. Vision Agent extracts raw text and counts diagrams  
3. Simplification Agent cleans and rewrites content  
4. Memory Agent applies user preferences  
5. Audio Agent narrates the simplified text  
6. Final output includes:
   - simplified text  
   - alt-text  
   - audio narration (.mp3)  
   - metadata  

---

## ✨ Features

- Supports any PDF or scanned worksheet  
- Simplifies complex text into clean, readable form  
- Automatically generates alt-text for diagrams  
- Produces audio narration for low-vision learners  
- Saves output locally in structured folders  
- Fully offline (no paid cloud required)  
- Easy to extend with better TTS or Gemini Vision if needed  

---

## 📂 Project Structure

```

ai-accessibility-teacher/
│
├── agents/
│   ├── vision_agent.py
│   ├── simplification_agent.py
│   ├── audio_agent.py
│   └── memory_agent.py
│
├── tools/
│   └── pdf_reader.py
│
├── samples/
│   └── sample.pdf
│
├── audio/
│   └── output.mp3
│
├── main.py
├── requirements.txt
└── README.md

````

---

## 🛠️ Installation

### 1. Clone the repository
```bash
git clone https://github.com/xenoz23/ai-accessibility-teacher.git
cd ai-accessibility-teacher
````

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Add a sample PDF

Place any `.pdf` file inside:

```
samples/
```

---

## ▶️ Usage

Run the pipeline:

```bash
python main.py
```

Outputs will appear in:

* `audio/output.mp3`
* terminal preview (simplified text + alt text)

---

## 🎧 Sample Audio Script (for testing)

A demo introduction is included in `test_audio_script.txt`:

```
Hello, my name is Narayan, and this is my AI Accessibility Teacher project...
```

This can be used to test TTS quality and demonstrate project value.

---

## 🎥 Demo Video (Optional for Kaggle)

Add your YouTube link here once ready.

---

## 🚀 Future Improvements

* Real-time classroom capture
* Support for full-textbook processing
* Better high-contrast image enhancement
* Voice-based interaction for Q&A
* Braille-ready file output
* Integration with Gemini 2.0 Vision for diagrams

---

## 📜 License

MIT License – free to use and modify.

---

## 🙌 Acknowledgements

This project was built during the **Google AI Agents Intensive (Nov 2025)** and inspired by the goal of making education more accessible for every learner.

```

---

# 🎉 Want a **thumbnail image**, **banner**, or **architecture diagram** for your README?
I can generate an image for your GitHub + Kaggle card.

Just say:  
👉 **"Make my project thumbnail"** or  
👉 **"Make my architecture diagram"**
```
