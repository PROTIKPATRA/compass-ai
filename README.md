# Compass

> A privacy-first AI orchestrator with a premium dark UI, built from scratch by Protik.

![Python](https://img.shields.io/badge/Python-3.11+-3776AB?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-2.3+-000000?logo=flask&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green.svg)

## Overview

**Compass** is a fully functional AI agent that runs locally on your machine. No data leaves your system. No subscriptions required. Just pure, intelligent conversation with a beautiful interface.

Built with Python, Flask, and a custom-designed dark UI featuring glassmorphism effects, animated gradients, and zero emojis for a professional aesthetic.

## Features

| Feature | Description |
|---------|-------------|
| **Privacy-First** | Runs entirely local — your conversations stay on your machine |
| **Premium UI** | Dark glassmorphism design with animated gradients and glow effects |
| **Memory** | Remembers context across your entire conversation |
| **Code Formatting** | Beautiful syntax highlighting for Python, Java, JavaScript, and more |
| **Fast Responses** | Powered by Groq's Llama 3.1 70B (free tier) |
| **No Emojis** | Clean, professional interface suitable for business use |
| **One-Click Deploy** | Share with friends via ngrok or Cloudflare tunnel |

## Tech Stack

- **Backend:** Python, Flask, OpenAI SDK
- **Frontend:** HTML5, CSS3 (custom animations), Vanilla JavaScript
- **AI Model:** Llama 3.1 70B via Groq API
- **Deployment:** Localhost, ngrok, Cloudflare Tunnel

## Quick Start

### Prerequisites

- Python 3.11+
- A free [Groq API key](https://console.groq.com)

### Installation

```bash
# Clone the repository
git clone https://github.com/protikpatra/compass-ai.git
cd compass-ai

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Configure API key
echo "GROQ_API_KEY=your_key_here" > .env

# Run Compass
python agent.py
