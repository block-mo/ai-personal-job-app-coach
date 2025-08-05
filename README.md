# AI Personal Job Application Coach

## Project Overview

AI Personal Job Application Coach is an intelligent assistant designed to help users optimize their job application process. It provides guidance on resume polishing, cover letter writing, career advice, and interactive chat support using advanced language models. The project features a user-friendly interface powered by Gradio, making it accessible for both technical and non-technical users.

## Tech Stack

- **Python 3.8+**
- **Gradio** (for web UI)
- **OpenAI API** (or other LLM providers)
- **Other Python libraries** (see requirements.txt)

## Installation Instructions

1. **Clone the repository:**
   ```bash
   git clone https://github.com/block-mo/ai-personal-job-app-coach.git
   cd ai-personal-job-app-coach
   ```
2. **Create and activate a virtual environment (recommended):**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```
3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
4. **Set up API keys:**
   - Create a `.env` file and add your OpenAI or other LLM provider API key:
     ```
     OPENAI_API_KEY=your_api_key_here
     ```

## Usage Guide

- **Run the Gradio demo:**
  ```bash
  python gradio_demo.py
  ```
- **Alternative demos:**
  - `gradio_demo_withapi.py` for API-based demo
  - `gradio_demo1.py` for additional UI variations
- **Core modules:**
  - `career_advisor.py`: Career advice logic
  - `cover_letter.py`: Cover letter generation
  - `resume_polisher.py`: Resume improvement
  - `llm_chat.py` & `simple_llm.py`: LLM chat and utility functions

## Deployment Steps

1. **Prepare environment:** Ensure all dependencies are installed and API keys are set.
2. **Run the application locally:**
   ```bash
   python gradio_demo.py
   ```
3. **Deploy to cloud (optional):**
   - Use platforms like Heroku, AWS, or Azure for deployment.
   - Configure environment variables and web server as needed.
   - For Docker deployment, create a `Dockerfile` and build the image.

## Folder Structure Overview

```
career_advisor.py         # Career advice logic
cover_letter.py           # Cover letter generation
resume_polisher.py        # Resume improvement
llm_chat.py               # LLM chat interface
simple_llm.py             # LLM utility functions
gradio_demo.py            # Main Gradio UI
gradio_demo_withapi.py    # Gradio UI with API integration
gradio_demo1.py           # Alternative Gradio UI
```

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

## Contribution Guidelines

- Fork the repository and create your branch.
- Submit pull requests with clear descriptions.
- Follow PEP8 and best practices for Python code.
- For major changes, open an issue first to discuss your proposal.
