# AI-Powered Agentic Workflow for Project Management

A reusable agentic system that helps technical project managers turn raw product ideas into well-defined **user stories, product features, and engineering tasks** — consistently and at scale. Built in two phases: first a library of composable AI agents, then an orchestrated workflow that uses them, piloted on an "Email Router" product spec.

## Phase 1 — a library of reusable agents (`phase_1/`)
A toolkit of single-purpose agents, each a building block for larger systems:
- **Direct prompt** and **augmented prompt** agents — baseline and persona/context-enhanced prompting.
- **Knowledge-augmented** and **RAG knowledge** agents — answers grounded in a knowledge base via retrieval.
- **Evaluation agent** — checks an output against criteria and feeds back corrections.
- **Routing agent** — sends each request to the most suitable agent.
- **Action-planning agent** — decomposes a goal into ordered steps.

## Phase 2 — the orchestrated workflow (`phase_2/`)
The agents above are composed into a **general-purpose project-management workflow** (`agentic_workflow.py`) that takes a product specification (`Product-Spec-Email-Router.txt`) and produces a structured development plan — user stories → features → engineering tasks — with evaluation loops to keep quality consistent.

## Why it matters
The same pattern — small, reusable, evaluable agents orchestrated by a router and a planner — is how you build agentic systems that *manage* work, not just automate a single task.

## Run it
Each phase has its own `README`. Set your LLM API key as an environment variable (a `.env` is git-ignored) and run the scripts.

---

*Completed as part of the Udacity Agentic AI nanodegree. Part of a series of AI/agent projects.*
