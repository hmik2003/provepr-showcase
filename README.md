# ProvePR and ProveTicket

[![Tests](https://github.com/hmik2003/provepr-showcase/actions/workflows/tests.yml/badge.svg)](https://github.com/hmik2003/provepr-showcase/actions/workflows/tests.yml)
![Python](https://img.shields.io/badge/Python-3.11%20to%203.13-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?logo=docker&logoColor=white)
[![License](https://img.shields.io/badge/license-MIT-blue)](LICENSE)

Two AI review tools for QA teams. One checks the ticket before work starts, the other checks the code before it is merged.

> **Public showcase version.** I share this repo to show my work. It is a demo version, not the one used inside any company, and it contains no company data, settings or credentials. All names, tickets and links in it are examples.

| Tool | What it checks | When it runs |
|------|----------------|--------------|
| **ProvePR** | Does the pull request do what its Jira ticket asked for? | When a pull request is opened or updated |
| **ProveTicket** | Is the Jira ticket clear enough to build and test? | When a ticket moves to To Do |

Both only advise. They never merge code, change a ticket's status or edit a ticket.

## ProvePR

1. Finds the Jira key in the pull request title.
2. Reads the ticket requirements and the code changes.
3. Marks each requirement as Covered, Partial, Missing or Unclear.
4. Lists findings by severity: Blocker, Major, Minor or Info.
5. Posts the review as a pull request comment and can send a Slack message.

If the title has no Jira key, or more than one, it skips the AI call and tells QA why.

## ProveTicket

Scores Story, Feature, Bug and Task tickets against their own checklist and comments with exactly what is missing. A bug ticket that only says "Checkout broken somehow." gets this comment:

> Your ticket is missing a few things that we need for quality before the developer starts. Please add:
> - **Description** (what is wrong?)
> - **Steps to reproduce** (how can someone hit this?)
> - **Expected** (what should happen?)
> - **Actual** (what happens instead?)
> - **Environment** (where did you see it?)

More in [docs/PROVETICKET.md](docs/PROVETICKET.md).

## Try it without any keys

Needs Python 3.11 to 3.13.

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt

pytest -q                        # all tests run offline
PYTHONPATH=src python scripts/demo_ticket_checks.py
```

On Windows PowerShell, run `$env:PYTHONPATH = "src"` first, then the `python` command.

## Use it with your own Jira and GitHub

Copy `.env.example` to `.env`, fill in your own keys and keep `PYTHONPATH` set to `src`:

```bash
export PYTHONPATH=src
python -m provepr connect                      # check GitHub and Jira access
python -m provepr review                       # free dry run, no AI call
python -m provepr review --yes                 # real AI review, printed only
python -m provepr review --yes --post          # also comment on the pull request
python -m provepr prd-gate --ticket DEMO-10    # check one ticket
python -m provepr serve                        # run as an HTTP service
```

An example GitHub Action is in [docs/example-github-action.yml](docs/example-github-action.yml), and deploy scripts for Google Cloud Run are in [scripts](scripts).

Reviews use a single Gemini call by default. For full agent mode, where the AI looks up the ticket and code changes itself, also run `pip install -r requirements-hermes.txt`. This is a large download because it includes Hermes Agent. The Docker image already includes it.

## Tests

The tests need no keys and no internet: Jira, GitHub, Slack and Gemini are replaced by fakes. CI runs them on Python 3.11, 3.12 and 3.13, then builds the Docker image, starts it, and checks that a review without the right secret is refused.

## Built with

Python, FastAPI, Hermes Agent, Google Gemini, Docker, Google Cloud Run, GitHub Actions, Jira API, Slack API and Pytest.

## Security

The tools use the smallest access they need. Details are in [SECURITY.md](SECURITY.md).

## Author

Ibrahim Kayani, SQA Engineer · [Portfolio](https://ibrahim-kayani.vercel.app) · [LinkedIn](https://linkedin.com/in/hmik)
