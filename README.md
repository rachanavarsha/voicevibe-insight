# VoiceVibe Insight

> **Real-time voice transcription + sentiment analysis** — built for Shine On Youth to give 1,000+ teens instant emotional feedback on how they communicate.

[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=flat&logo=python&logoColor=white)](https://python.org)
[![Flask](https://img.shields.io/badge/Flask-000000?style=flat&logo=flask&logoColor=white)](https://flask.palletsprojects.com)
[![NLP](https://img.shields.io/badge/NLP-TextBlob-brightgreen?style=flat)](https://textblob.readthedocs.io)
[![Firebase](https://img.shields.io/badge/Firebase-FFCA28?style=flat&logo=firebase&logoColor=black)](https://firebase.google.com)

---

## Overview

VoiceVibe Insight is a real-time web application that transcribes live speech using the browser's **Web Speech API** and scores the sentiment of what's being said. It gives users instant, actionable feedback to build confidence in how they express themselves — designed specifically for the teen mental health platform **Shine On Youth**.

Achieved **90%+ transcription accuracy** in production with low-latency feedback loops.

## Architecture

```
Browser (Web Speech API)
        │
        │ Live audio → text transcript
        ▼
┌──────────────────────────────────┐
│         Flask Backend            │
│                                  │
│  POST /analyze                   │
│  ┌───────────────────────────┐   │
│  │  TextBlob NLP Pipeline    │   │
│  │  - Polarity score         │   │
│  │  - Subjectivity score     │   │
│  │  - Confidence feedback    │   │
│  └───────────────────────────┘   │
└──────────────────────────────────┘
        │
        ▼
  Instant feedback card
  (positive / hesitant / factual)

        +

Firebase Realtime Database
  → Oath tracker (community engagement)
```

## Features

- **Live transcription** using Web Speech API — no audio uploads, fully browser-native
- **Sentiment scoring** (polarity + subjectivity) via TextBlob NLP
- **Actionable feedback** — personalized tips to sound more confident and authentic
- **Community oath tracker** — Firebase Realtime Database powers live counter for teen affirmations
- **REST API** — clean `POST /analyze` endpoint, easily extendable to other frontends
- **Low-latency** — sub-200ms response time for real-time feel

## Tech Stack

| Component | Technology |
|---|---|
| Backend | Python · Flask |
| NLP | TextBlob (polarity + subjectivity analysis) |
| Speech Recognition | Web Speech API (browser-native) |
| Community Features | Firebase Realtime Database |
| Frontend | HTML5 · CSS3 · JavaScript |
| Deployment | REST API (production at Shine On Youth) |

## Project Structure

```
voicevibe-insight/
├── app.py              # Flask app — sentiment analysis endpoint
├── templates/
│   └── index.html      # Live transcription UI
├── static/
│   └── style.css
├── requirements.txt
└── README.md
```

## Core API

### `POST /analyze`

Analyzes the sentiment of a text input (transcribed speech).

**Request**
```json
{
  "text": "I feel really nervous about speaking in front of people."
}
```

**Response**
```json
{
  "feedback": "Your speech sounds a bit hesitant. Try to speak with more confidence and positivity!"
}
```

**Sentiment Logic**

| Condition | Feedback |
|---|---|
| `polarity < 0` | Hesitant — encourage confidence |
| `subjectivity < 0.5` | Factual — encourage personal expression |
| Otherwise | Positive reinforcement |

## Running Locally

```bash
git clone https://github.com/rachanavarsha/voicevibe-insight.git
cd voicevibe-insight
pip install -r requirements.txt
python app.py
# Open http://localhost:5000
```

## Impact

- Deployed for **1,000+ teens** at Shine On Youth (non-profit)
- **25% increase** in user engagement after launch
- **90%+ transcription accuracy** in real-world conditions
- Used by teens as a confidence-building tool for public speaking and daily journaling
