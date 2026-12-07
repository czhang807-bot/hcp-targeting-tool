# HCP Opportunity & Targeting Copilot

An applied-AI application that helps commercial analytics users identify high-opportunity healthcare providers and understand the factors driving their priority.

## Primary User

A commercial analytics manager supporting HCP targeting and field strategy for a pharmaceutical therapy.

## Example Question

Which cardiologists in Washington should we prioritize for Therapy X, and what is driving their opportunity?

## What the Application Will Do

1. Translate a business question into a structured analysis plan.
2. Select approved targeting metrics.
3. Calculate metrics using tested SQL and Python.
4. Rank HCPs using a transparent opportunity score.
5. Explain the factors driving each HCP's ranking.
6. Retrieve relevant methodology and therapy evidence.
7. Generate a recommendation supported by calculations and cited sources.

## MVP Scope

The first version will include:

- One synthetic cardiology therapy
- Synthetic patient and HCP data
- One HCP targeting workflow
- Three to five governed opportunity metrics
- Controlled SQL and Python tools
- Transparent HCP ranking
- A curated RAG knowledge base
- One LangGraph workflow
- FastAPI, Docker, testing, CI/CD, and deployment

## Non-Goals

The first version will not include:

- Real patient, claims, or client data
- A general-purpose healthcare chatbot
- Autonomous access to production databases
- Multiple disease areas
- Complex machine-learning models unless they provide measurable value
- Enterprise-scale infrastructure

## Current Status

Week 1: Project definition and repository setup.

## Running the Application

```powershell
python -m app