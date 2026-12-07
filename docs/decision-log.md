\# Project Decision Log



\## Decision 001: Use an LLM as the Workflow Coordinator



\### Status



Accepted



\### Context



Commercial analytics users often express HCP targeting questions in ambiguous business language. For example:



> Which cardiologists in Washington should we prioritize for Therapy X, and what is driving their opportunity?



Answering this requires translating the question into filters, approved metrics, analytical steps, evidence needs, and an understandable recommendation.



\### Decision



The LLM will be responsible for:



\- Interpreting the user's business question

\- Producing a structured analysis request

\- Identifying when clarification is required

\- Selecting approved analytical tools

\- Retrieving relevant supporting evidence

\- Explaining calculated results

\- Generating a grounded recommendation



The LLM will not calculate metrics, write unrestricted SQL, redefine metric formulas, or directly modify data.



Tested SQL and Python will be responsible for:



\- Cohort construction

\- Metric calculations

\- Data validation

\- Opportunity scoring

\- HCP ranking

\- Reproducible analytical outputs



\### Rationale



An LLM is useful where language interpretation, workflow selection, and explanation are required. Deterministic code is more appropriate where numerical correctness and reproducibility are required.



This separation allows the application to benefit from an LLM without allowing probabilistic model behavior to control the underlying calculations.



\### Consequences



\- LLM outputs must follow validated schemas.

\- The LLM may only use approved metrics and tools.

\- Calculations must be independently testable.

\- Recommendations must be traceable to calculated data or retrieved evidence.

\- Unsupported or ambiguous requests must trigger clarification rather than guessing.



