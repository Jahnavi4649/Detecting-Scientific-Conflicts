**Assignment 1 — Detecting Scientific Conflicts with Prompting**

This project compares two prompting strategies for identifying disagreements between two scientific research papers. Each prompting strategy receives the same excerpts for each of three paper pairs, which produces six JSON outputs. These outputs are compared manually with the gold labels.

run.py compares the direct and evidence-first prompts in prompts.json on three paper pairs from inputs/ and stores the responses to outputs/. Paper details and reference answers are in gold_labels/.

**Running on macOS**

1. Set up the python environment from the repository folder:

```bash 
python3 -m venv .venv
source .venv/bin/activate
python -m pip install google-genai
```
2. Get your API key from Google AI Studio. Run 
```bash
read -rs GEMINI_API_KEY
```
Paste your API key and press ENTER.

3. In the same terminal window, run :
```bash
export GEMINI_API_KEY
python run.py
```
This project used **gemini-3.6-flash**.
Each run writes six JSON files to outputs/ (one output per pair and strategy). Different responses may be generated for each run, and rerunning overwrites the existing outputs. 

To use a different LLM, update the client setup and **call_model()** in run.py.

