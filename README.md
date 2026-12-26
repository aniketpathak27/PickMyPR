# PickMyPR

Find beginner-friendly(# good first issue) GitHub issues that are still free to work on.

## The problem

A "good first issue" label doesn't tell you whether someone is already working on that issue. PickMyPR helps you find open issues and check whether one is assigned before you spend time on it.

## Features

- **Search issues** (`search.py`): search open, unassigned "good first issue" issues by language and keyword. Shows the 10 most recently updated results with title, last update date, comment count and link.
- **Check one issue** (`main.py`): paste an issue link to see its title and whether it is assigned.

## Requirements

- Python 3.12 or newer
- Git
- An internet connection

## Setup

```bash
git clone https://github.com/aniketpathak27/PickMyPR.git
cd PickMyPR
python -m venv .venv
```

Activate the virtual environment:

```bash
# Windows (PowerShell)
.venv\Scripts\activate

# Linux / macOS
source .venv/bin/activate
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

## Usage

### Search for issues

```bash
python search.py
```

```text
Enter language: python
Keyword to support: flask
```

### Check a single issue

```bash
python main.py
```

Paste a link in this form when asked:

```text
https://github.com/OWNER/REPO/issues/NUMBER
```

## Limitations

- "Unassigned" doesn't guarantee an issue is free. Someone may have asked for it in the comments or opened a pull request.
- Requests are made without a token, so GitHub limits how many you can make. If you hit the limit, wait a little and try again.
- `main.py` expects a correctly formed issue link.

## Roadmap

- [x] Check whether an issue is assigned
- [x] Search by language and keyword
- [ ] Number the search results and check a chosen one
- [ ] Handle errors and invalid input
- [ ] Detect claim comments and linked pull requests
- [ ] Availability score with reasons
- [ ] Web interface
- [ ] Skill-based recommendations

## Built with

Python, [Requests](https://requests.readthedocs.io/) and the [GitHub REST API](https://docs.github.com/en/rest).