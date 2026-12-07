\# Planned MVP Architecture



```mermaid

flowchart TD

&#x20;   U\[Commercial analytics user] --> P\[LLM planner]

&#x20;   P --> V\[Validated analysis plan]

&#x20;   V --> T\[Controlled SQL and Python tools]

&#x20;   T --> D\[(Synthetic healthcare database)]

&#x20;   T --> R\[HCP metrics and ranking]

&#x20;   V --> K\[RAG evidence retrieval]

&#x20;   R --> G\[Grounded response generator]

&#x20;   K --> G

&#x20;   G --> U

```



\## Responsibilities



\- The LLM interprets the question and coordinates the workflow.

\- Pydantic validates the analysis plan and tool arguments.

\- SQL and Python calculate metrics and rank HCPs.

\- RAG retrieves supporting definitions, methodology, and evidence.

\- The response generator combines calculated results with cited evidence.

