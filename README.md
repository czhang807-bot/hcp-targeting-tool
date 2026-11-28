# HCP Opportunity and Targeting Copilot

## Product

The HCP Opportunity and Targeting Copilot helps a commercial analytics manager identify which healthcare providers to prioritize for a therapy and understand the drivers behind their opportunity.

The first implementation will demonstrate the workflow using a fictional cardiology therapy and synthetic healthcare data.

## Example question

Which cardiologists in Washington should we prioritize for Therapy X, and what is driving their opportunity?

## Decision supported

The product helps a commercial team determine which HCPs should be reviewed first for potential prioritization. It provides decision support rather than making an autonomous targeting decision.

## MVP scope

The first working version will include:

- One fictional cardiology therapy
- Synthetic HCP, patient, diagnosis, treatment, and attribution data
- Approved opportunity metrics calculated in SQL and Python
- A transparent HCP ranking
- Natural-language request interpretation
- Controlled tool calling
- Supporting evidence with citations
- Tests, evaluation, an API, and a simple interface

The shared workflow will be designed so that additional disease areas can be added through approved disease-specific configurations.

## Non-goals

The MVP will not include:

- Real patient, client, or proprietary claims data
- A general-purpose healthcare chatbot
- Unrestricted model-generated SQL
- Autonomous sales targeting or clinical recommendations
- Multiple agents
- Required predictive modeling
- Enterprise-scale infrastructure

## Design principle

The LLM will interpret requests, select approved capabilities, retrieve evidence, and explain results. Tested SQL and Python will perform cohort construction, metric calculation, and ranking.

## Local development

### Requirements

- Python 3.12
- uv

### Start the application

```powershell
uv run python -m app
```

A successful startup returns JSON with `"status": "ready"`.

### Run the tests

```powershell
uv run python -m unittest discover -s tests/unit -v
```