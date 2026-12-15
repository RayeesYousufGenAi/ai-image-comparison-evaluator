# Interview Preparation — `ai-image-comparison-evaluator`

- **Category:** Data Annotation and Dataset Engineering
- **Target Role:** Image & Video Annotator
- **Architecture:** Weighted alignment/aesthetics scoring with artifact severity penalties.
- **Key Design Decision:** Penalizing critical anatomical/text artifacts more heavily than minor blur.
- **Testing & Quality:** Automated unit/integration tests run offline without paid API keys (`1/1` passing).
- **Limitations:** Baseline deterministic heuristics are designed for reproducible benchmarking and should be paired with human expert review in production.
- **Common Interview Question:** *How would you extend `ai-image-comparison-evaluator` for production scale?* Add persistent storage (PostgreSQL), async worker queues, configurable rubric weights, and human-in-the-loop audit logs.
