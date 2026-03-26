# Alice's adventures in wonderland_ 

> *NESTED LITERARY PUZZLES*

## Overview

Our project is a CLI interface based library app with the following feature :

- Measure the **lexical diversity** 
- Extract the **the most use word** 
- Identify all the **characters** and **locations**
- Generate a **summary** of the book
- Find the **5 most similar books** in the collection
- Compile everything into a single **book card**
- And **many more** that will be implemented in the future

## Installation

**Requirements:** Python 3.9 or latest version

```bash
# Clone the repository
git clone git@github.com:EpitechBachelorPromo2028/B-AIA-200-TLS-2-1-aliceinwonderland-7.git
cd bookworm
 
# Create a virtual environment (recommended)
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
 
# Install dependencies
pip install -r requirements.txt
```

---

## How to use

Now you can run with the following command

```bash
python bookworm.py --<flag> <BOOK_ID>

# Exemple
python bookworm.py --lexdiv 11
```

## CLI Flag

| Flag | Argument | Description |
|---|---|---|
| `--lexdiv` | `<ID>` | Compute lexical diversity metrics |
| `--topics` | `<ID>` | Extract top 10 topic words per section |
| `--entities` | `<ID>` | Extract characters and locations |
| `--summarize` | `<ID>` | Generate a short summary |
| `--similar` | `<ID>` | Find 5 most similar books |
| `--card` | `<ID>` | Generate a full book card (all of the above) |
---

## Project Structure

```
bookworm/
│ 
├── bookworm.py          # Main CLI and Flag
│ 
├── requirements.txt     # Python dependencies
│ 
├── README.md
│ 
└── models/              # Models stored      
    └── models_trained.joblib
```
