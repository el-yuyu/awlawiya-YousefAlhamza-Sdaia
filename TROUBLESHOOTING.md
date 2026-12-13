# Fix common issues

| Symptom | Do this |
|---|---|
| Colab opens the instructor's read-only file | Save a Drive copy once, or download and upload the notebook. Return to your Drive copy for every session. |
| Python files disappeared | The Colab runtime resets independently of your saved notebook. Run Setup and the marked file cells again through the current stage. |
| GitHub did not receive Ctrl+S | Drive save is not GitHub save. Use the GitHub save menu and check your branch history. |
| CI starts at the wrong day | Set and save the single STAGE assignment. Keep the first-line markers and the outer literal write() calls. |
| OAuth list is missing my repository | Check ownership and the account's OAuth settings. Use the notebook download/upload route if restricted. |
| No workflow runs | Check Actions availability, branch prefix, and that your repository contains the original .github/workflows folder. |
| Health succeeds but readiness is 503 | Check that model/priority.json was generated, conforms to the expected format, and that MODEL_PATH is correct. |
| Day 2 tests pass but the port or title check fails | Edit the marked `compose.yaml` file cell so the host default is 8081 and the container target is 8000. Update `.env.example` to `API_PORT=8081` and add the OCI image title in the marked Dockerfile cell. Save the same notebook to GitHub. |
| Local port in use | Change the host API_PORT and leave the in-container port at 8000. The GitHub path does not require a local Docker installation. |
| Day 3: pytest passes but **Review quality gates** fails | Read the failed step log. Fix any Ruff, formatting, or mypy errors first. If those passed and review is pending, keep your PR open and complete the real review before recording `Reviewer decision: accept`. Save to GitHub again. That failed run will not produce the final Stage 3 artifact; use it from the repaired green run. |
| Red check does not block merging | Use green evidence as a human gate, or have the instructor demonstrate branch rules in a supported repository. |
| A release has no tag run, or **Verify release source** fails | Check that you created a new tag with a lowercase `v`, exactly three dot-separated numbers, and no suffix (`v1.0.0` or `v1.0.1`). Target the verified Stage 3 commit on `main`. If the tag was wrong, create a new valid one rather than moving it. |
| GHCR upload or pull is denied | Check the package's Actions access and account policy. Use the permitted instructor fallback; never publish private work to repair access. |
