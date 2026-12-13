# Awlawiya | Evidence rubric

Use this to review the same project you built across three days. No separate assignment. This guide describes evidence quality; any cohort grading weights or deadline come from your instructor.

| Criterion | Complete evidence | Partial evidence |
|---|---|---|
| REST contract | Valid 200, invalid 422, and 503 for a valid prediction when the model is unavailable; consistent inputs and response in the README/OpenAPI. | Happy path only, or an error is stated but not observed. |
| Docker and Compose | Real HTTP smoke plus the running `127.0.0.1:8081` mapping and your image title in the port/label check. | Successful build or internal smoke only, with no proof of the host port and title. |
| Automated tests | Unit, HTTP integration and model behavior checks, including your new Day 1 case and the intended threshold case. | Starter result only, or tests without relevant coverage shown. |
| CI/CD | Intentional red and repaired green; a new tag matching the verified main commit; publication and HTTP staging check for the exact image digest. | Good CI without proved publication/staging, or evidence that refers to different commits/images. |
| Architecture and settings | A diagram and brief explanation that tie the HTTP, prediction, model loading, and settings layers to your actual files. | Names the layers but doesn't show the boundary or failure behavior. |
| Review and code quality | One actionable peer/instructor comment and response in your PR, and green Ruff, mypy, and pytest from the relevant commit. | Automation is green but the review is missing, or review alone without applicable checks. |
| Reproducible handoff | One final notebook, readable README and architecture, executable Stage 3 artifact, and links the reviewer can open. | The project is inspectable but a material link or artifact is missing. |

**Not demonstrated** means no inspectable evidence is available for the criterion. A platform restriction is recorded separately from a software failure. Use an offline ZIP or instructor demonstration only when your instructor approves that route; class materials do not count an unrun learner release as published.

## Example excerpt: an infrastructure block reported correctly

This fictional excerpt shows the format; it is not a solution, actual learner submission, or substitute for [the complete handoff](SUBMISSION.md#copyable-handoff).

- **Runtime:** my Day 2 Actions URL and commit SHA; HTTP smoke passed; host mapping was `127.0.0.1:8081`; image title was `Awlawiya — learner demo`. A Stage 3 verification run can be used instead if it shows the same checks.
- **Review:** my reviewed PR URL and comment; the threshold test failed intentionally in the first run and passed after repair in the linked run.
- **Release:** v1.0.0; GHCR publish blocked by package permissions. Image digest not produced; staging not run. Include my actual workflow URL and error.
- **Reviewable source:** final notebook, README, architecture, and Stage 3 artifact from my own green run. When allowed, attach the offline ZIP through the agreed channel.
- **Instructor demonstration:** if provided, label it separately. Do not copy its digest into the learner's release field.

For a successful release, replace the blocker details with your own tag, exact image digest and staging HTTP pass, all linked to the same source commit.
