# Course plan | Software Engineering Practices for AI Systems

**Format:** Three workshop days, 20 slides per day, beginner to intermediate, and one cumulative project. No preset start, end, lesson duration, or time of day. Schedule breaks for the cohort. Students use one notebook and continue from the same project checkpoint.

**Entry skills:** Basic Python functions, dictionaries, and reading a test. The setup guide covers repository, branch, notebook, and commit creation. The starter supplies a small model trained on synthetic tickets; learners do not retrain it.

**Project gate:** Awlawiya is a synthetic support priority API. A reliable release needs a stable REST contract, separate prediction logic and settings, model behavior checks, Compose proof, review, and deployment evidence from a clean staging runner.

| Day | Concept sequence | Workshop change | Exit evidence |
|---|---|---|---|
| 1 | Request/response and OpenAPI → validation and status → clean layers/settings → unit and API tests | Trace the provided FastAPI slice, predict a validation result and justify the contract, then add a test and start your README. | Valid result with model version; a 422; a 503 on missing model; green milestone commit. |
| 2 | Image/container → Dockerfile/settings/ports → Compose/readiness → repeatable model behavior | Add an OCI label, change a host port without changing the network contract, and verify both predictions. | Real Compose job with HTTP smoke, actual port mapping, and image title; start the architecture sketch. |
| 3 | PR review → lint/type/behavior checks → GitHub Actions triggers and permissions → tagged release and digest | Add a compile check, show and repair one controlled regression, peer-review, release, and verify staging. | One handoff: repository, reviewed PR, failed/repaired checks, exact deployed digest, and reproducible artifact. |

**Instructor note:** Day 3 assumes learners can already navigate their own branch, find a run, and match its SHA. Use one learner-account rehearsal before class. Review the [evidence rubric](RUBRIC.md) and agree on a fallback for real permissions or quota blocks before Day 3.

**Daily rhythm:** Ask one practical question, show one request or failure, let learners make a controlled change, and verify it before moving on. Keep the lab and verification when class time is tight; cut repeated demos. Slides 11/12 are the question and immediate explanation. Each deck links to the exact notebook section for that step.

**Slide decks:** [Day 1](docs/day1.html) · [Day 2](docs/day2.html) · [Day 3](docs/day3.html). In the offline package, open `docs/index.html` in your browser. On GitHub, the [slide outline](docs/slides.txt) is directly readable even without Pages.

**Objective coverage:** The [acceptance checklist](SUBMISSION.md#acceptance-checklist-no-separate-assignment) maps all seven objectives to evidence. [SDAIA AE-204](https://sdaiaacademy.github.io/ae-204/) informs the specify, implement, verify and review methodology; Awlawiya is an original course and not the Academy's AE-204 syllabus.
