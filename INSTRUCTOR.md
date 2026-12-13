# Facilitation and release checklist

**No fixed hours.** Keep this sequence each day: concept → live example → guided change → learner check. If the session is compressed, skip repeated demos and optional detours rather than the lab, feedback, or acceptance proof. Avoid asking learners to train models, manually copy application files, or install Docker in hosted Colab.

- **Day 1:** ask which layer should own the threshold. Have every learner add a validation case in the file cell. Confirm that notebook saves reach each learner's own branch.
- **Day 2:** explain the same request before and after containerization. Show health and readiness separately. Every learner should inspect an actual Compose run, not a simulated output.
- **Day 3:** stage a failing boundary test before you show its repair. Model one peer review before learners do their own. Ask: “What should happen at a score of exactly 0.5, and which test proves it?” Check the actual PR comment and learner reply; a green run only checks the saved review marker and automated checks. Reserve the release step for a verified source commit. Demonstrate `v1.0.0` as the tag and put “training release” in the separate release title. Deployment is temporary staging, not a public endpoint.

**Keep onboarding free:** Use free Google and GitHub accounts; do not ask students for payment details, access tokens, API keys, GPU, or Colab Pro. The Actions token is provided by GitHub in the workflow. Teach the Colab menu or native notebook upload only. The experimental Drive autosync is outside the learner workshop.

**Prepare:** Python basics, GitHub account and Actions access, Drive/Colab, permitted repository visibility, workflow and package permissions, reviewer access, and optional local Docker. If accounts need a fallback, test an instructor-owned training repository first and have the learner record the corresponding evidence. Decide a submission channel and access policy before the cohort starts.

**Pre-release QA on a learner-equivalent account:** open all three slide-to-Colab links; create a learner repo from the template; save to Drive, close, reopen and commit; confirm each stage runs; intentionally fail a controlled test and restore it; verify the tag reaches GHCR and staging pulls the exact digest; have a separate reviewer leave one useful PR comment and confirm they can open the linked runs and download the green Stage 3 artifact; reproduce with Docker Compose. Don't describe any result as tested before the run exists.

**Workshop map:** D1 -> REST, introductory tests, architecture and settings; D2 -> Docker/Compose and behavior tests and runtime config; D3 -> review/static analysis and CI/CD with one final deliverable. AE-204 is a methodology reference, not the curriculum source for FastAPI, Docker, or the project.
