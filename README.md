# Local Python Chatbot

A lightweight command-line chatbot built with Python and Hugging Face Transformers. It uses the `distilgpt2` text-generation model to generate responses locally after the model has been downloaded.

## Features

- Interactive command-line conversation loop
- Text generation with the `distilgpt2` model
- Configurable generation settings (token limit, sampling, temperature and top-p)
- Exit commands: `quit`, `exit` or `bye`

## Tech Stack

- Python
- Hugging Face Transformers
- DistilGPT-2

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/Sathvidhu/Chatbot.git
cd Chatbot
```

### 2. Create and activate a virtual environment

Windows (PowerShell):

```powershell
python -m venv .venv
.venv\\Scripts\\Activate.ps1
```

macOS / Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install transformers torch
```

### 4. Run

```bash
python main.py
```

The first run may download the model, so an internet connection is required initially. Subsequent runs can use the cached model.

## Project Structure

```text
Chatbot/
└── main.py
```

## Notes

This is an experimental, small language-model chatbot. DistilGPT-2 is a general text-generation model rather than a dialogue-specialized assistant, so responses may be repetitive, incomplete or factually incorrect. Do not use it as a source of critical advice.

## Future Improvements

- Add conversation history and context management
- Add input validation and graceful model-loading errors
- Add a requirements.txt file
- Explore instruction-tuned conversational models

## License

No license is currently specified. All rights remain with the respective copyright holders unless a license is added to this repository.
