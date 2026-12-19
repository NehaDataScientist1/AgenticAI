<div align="center">

# 🤖 AgenticAI

### Agent, LLM and application experiments

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-7B2FF7?style=flat-square)
![LangGraph](https://img.shields.io/badge/LangGraph-00B8D9?style=flat-square)

</div>

> A collection of independent experiments and demos. The repository does not define one shared application or environment; dependencies and setup vary by folder.

## Contents

| Path | Verified contents |
|---|---|
| `21st-  Crew ai agents/` | CrewAI notebooks using Google, OpenAI, Gemini, Groq and search integrations; some notebooks mount Google Drive or run in Colab. |
| `Agentic AI IDE/` | Phidata/Groq agent scripts, a YFinance tool example, and a LangChain agent notebook. |
| `Cline/` | Tkinter calculator and Pygame snake game. |
| `DEEPMIND_GEMINI_AI/` | Streamlit text and image question-answering examples using the Google Generative AI SDK. |
| `Langgraph/` | LangGraph quickstart, multi-node and API notebooks. |
| `Promt_Engineering/Prompting_Project_1/` | Prompt construction, retrieval and Streamlit examples using OpenAI or Gemini libraries. |
| `langchain_gemini/` | Gemini/LangChain notebooks for prompts, translation, API checks and Hugging Face embeddings. |
| `langchain_langsmith/` | Gemini and LangChain example script. |
| `langchain_openapi/` | OpenAI and LangChain notebooks and Streamlit scripts. |
| `kilo_snake_game/` | Pygame snake game with a local requirements file. |
| `trip_booking_app/` | Multi-page Streamlit Goa trip-booking demo; see its [project README](trip_booking_app/README.md). |

## Getting started

Clone the repository and enter the folder for the experiment you want. Most folders do not have a shared requirements file, so use the install cells in each notebook or install the dependencies imported by that script in an isolated virtual environment.

For the documented trip-booking demo:

```bash
cd trip_booking_app
python -m venv .venv
# Activate the virtual environment, then:
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

For the snake game:

```bash
cd kilo_snake_game
python -m pip install -r requirements.txt
python snake_game.py
```

Notebooks that use Google Colab services, Drive mounts, hosted model APIs or credentials may require adaptation for local execution. Keep credentials out of notebooks and source control. Some scripts contain placeholder credentials or hard-coded placeholder assignments; review those before running them.

## Scope and limitations

- Examples are independent and have no repository-wide dependency lock or test command.
- Model/provider availability and notebook setup can change; follow each notebook's setup cells.
- No performance or evaluation claims are made here.
