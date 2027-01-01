# Graph Analyzer

A multimodal CLI tool that uses Claude's vision capabilities to analyze graph images and answer follow-up questions about them in a conversational interface.

## What it does

1. Opens a file picker dialog for you to select a graph image
2. Sends the image to Claude (claude-sonnet-5-6) which identifies and describes the graph
3. Enters a chat loop where you can ask follow-up questions about the graph

Supported image formats: PNG, JPG/JPEG, GIF, BMP, WEBP

## Setup

**1. Clone the repo and create a virtual environment**

```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
```

**2. Install dependencies**

```bash
pip install -r requirements.txt
```

**3. Configure your API key**

Create a `.env` file in the project root:

```
ANTHROPIC_API_KEY=your_api_key_here
```

Get an API key at [console.anthropic.com](https://console.anthropic.com).

## Usage

```bash
python main.py
```

- A file picker window will open — select your graph image
- Claude will analyze and describe the graph
- Type follow-up questions at the prompt, or type `exit` to quit

## Project structure

```
├── main.py               # Entry point and main chat loop
├── PromptClaude.py       # Claude API calls and chat history management
├── GatherImage.py        # File picker and image-to-base64 encoding
├── GraphResponseModel.py # Pydantic response model for structured output
├── Extension.py          # File extension parsing utility
└── requirements.txt      # Python dependencies
```
