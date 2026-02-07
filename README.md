# Banking Bot with Mistral AI

A sophisticated banking assistant built with Streamlit and Mistral AI's large language model.

## Setup Instructions

### Prerequisites
- Python 3.8+
- Virtual environment (already created)

### Installation

1. **Activate the virtual environment:**
   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

2. **Install dependencies:**
   ```powershell
   pip install -r requirements.txt
   ```

### Running the Application

```powershell
streamlit run banking_bot.py
```

The application will be available at: **http://localhost:8501**

## Features

- 🤖 AI-powered banking assistant using Mistral AI
- 💬 Real-time chat interface
- 🔧 Adjustable temperature for response creativity
- 📊 Full conversation history
- 🏦 Banking-focused responses
- 🎨 Professional banking UI theme

## Configuration

### API Key
The Mistral AI API key is configured in `banking_bot.py`. Keep it private and secure.

### Model
Currently using: `mistral-large-latest` (Mistral's most capable model)

### Adjustable Settings
- **Temperature**: Control the creativity of responses (0.0 = deterministic, 1.0 = creative)
- **Model Selection**: Choose from available Mistral models in the sidebar

## Banking Services Supported

The bot can assist with:
- Account inquiries and information
- Transaction details and history
- Loan calculations and information
- Banking services explanation
- General financial guidance
- Account management support

## Disclaimer

This bot provides general banking information only and should not be considered a substitute for professional financial advice. Always consult with a qualified financial advisor for important banking decisions.

## Support

For issues or questions, check:
- Mistral AI documentation: https://docs.mistral.ai/
- Streamlit documentation: https://docs.streamlit.io/

---

Created: February 2026
