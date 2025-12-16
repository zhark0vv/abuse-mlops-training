## ADR 0001: Repository Structure

- **Status:** Accepted
- **Context:** Need a production-lean structure for a growing ML system (training + inference).
- **Decision:** Use `src/` package layout with configs, pipelines, scripts, tests, infra, docs. Data, artifacts, and MLflow runs stay out of git.
- **Consequences:** Clear separation of responsibilities, easier CI/CD wiring, ready for MLflow/DVC later.
