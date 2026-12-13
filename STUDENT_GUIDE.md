# Student guide | Set up, save, and submit Awlawiya

You need a free Google account and a free GitHub account. You do not need a payment method, a paid subscription, an API key, a personal access token, or Docker on your computer. GitHub runs Docker for this workshop. Do not publish personal data or credentials.

## 1. Create your GitHub repository

1. Sign in to GitHub. Open [Create from the Awlawiya template](https://github.com/almiyead-rgb/awlawiya-ai-software-workshop/generate). Alternatively, open the instructor repository and choose **Use this template → Create a new repository**.
2. Set **Owner** to your own account. Use a name such as `awlawiya-yourname`, for example `awlawiya-noura`. Leave **Include all branches** off so you only copy the starter's default branch. Use private visibility unless your instructor has explicitly allowed public work. Actions availability for private repositories depends on account limits and policy; use the instructor's approved training repository if blocked. Do not upgrade or enable billing for class.
3. Select **Create repository**. Confirm you see `notebooks/`, `tools/`, and `.github/workflows/`. Do not create an empty repository for submission: it will not have the workshop workflow. If GitHub prompts, enable Actions in **your** repository.
4. From the repository's branch selector, start on `main`. Enter `workshop/yourname` (example: `workshop/noura`), then select **Create branch from main**. This is your working branch for all three days. Keep `main` for the final merge and release.

## 2. Create and name your Colab notebook

1. Open the [starter notebook in Colab](https://colab.research.google.com/github/almiyead-rgb/awlawiya-ai-software-workshop/blob/ba4b857fe74eb5804fcf0a3395bdb7262a77b053/notebooks/Awlawiya.ipynb#scrollTo=start). Choose **File → Save a copy in Drive**. That makes a **new editable notebook for you** with all workshop cells already in it. Do not use a blank notebook or create a new one every day.
2. Click the title at the top of your Drive copy and rename it, for example `Awlawiya_Noura.ipynb`. You can use your name or the learner ID your instructor requests.
3. In Drive your copy can have your name. In GitHub the workflow looks for the exact, case-sensitive path **`notebooks/Awlawiya.ipynb`**. Keep that destination unchanged.
4. Reopen your own Drive copy the next day. If the runtime resets, run Setup and the completed sections in order. Do not rewrite or remove the cell markers. If you cannot open the starter from GitHub, download it from the workshop page, use **File → Upload notebook** in Colab, and rename the resulting editable copy.

## 3. Connect Colab and make your first commit

1. For your first setup check, add a short, non-sensitive Markdown note in your Drive copy, such as “Day 1 setup check”. Then choose **File → Save a copy in GitHub**. Colab may ask you to authorize its official GitHub connection once; use your own account. Do not generate or paste a token. If your account will not authorize it, use the upload fallback below.
2. In the GitHub save dialog select this destination:

   | Field | Example |
   |---|---|
   | Repository | `your-github-name/awlawiya-noura` |
   | Branch | `workshop/noura` |
   | File path | `notebooks/Awlawiya.ipynb` |
   | Commit message | `Day 1: confirm notebook setup` |

3. Select **OK/Save**. Colab creates the GitHub commit for you; there is no separate `git commit` or `git push` command. Open **your** repository, select your branch, and open the notebook's **History** to confirm your message and commit SHA. Then open **Actions** and check the run for that same branch and SHA.
4. A green setup run confirms your connection, not Day 1 completion. If you do not see a new commit, confirm that the note was saved and that you selected your own repository, branch, and the exact path. Do not change the model or tests just to create a commit.

**Two different saves:** Ctrl+S or **File → Save** saves to Drive only. **File → Save a copy in GitHub** creates the commit when you confirm the destination. GitHub Actions then starts automatically. There is no background Drive-to-GitHub sync in the workshop.

**Upload fallback:** In the Drive copy, use **File → Download → Download .ipynb**. Rename the downloaded file locally to `Awlawiya.ipynb`. In your own repository switch to `workshop/yourname`, **open the existing `notebooks/` folder**, then choose **Add file → Upload files**. Upload the downloaded file with that exact name and commit to the workshop branch. Check that you replaced `notebooks/Awlawiya.ipynb`, not a different file or a file in the repository root.

## 4. Make one checkpoint per day

**Day 3 workflow edit:** Before you try the threshold change, copy the YAML step from D3.A in your notebook into `.github/workflows/workshop.yml` on **your own workshop branch**, directly above **Install and test**. Commit the workflow change in GitHub. In **Actions → Verify workshop**, check that **Compile Python source** runs before **Install and test**.

| When | Save and verify |
|---|---|
| Day 1 | Leave `STAGE = 1`, complete the API lab, and GitHub-save with `Day 1: complete model API`. In D1.C, add a distinct invalid-input case to the marked `tests/test_api.py` file cell and assert HTTP 422. Verify the changed test in your commit and the green branch push run. The unmodified starter has 7 tests; one added case yields 8. |
| Day 2 | Set `STAGE = 2`, complete the container lab, and GitHub-save with `Day 2: verify Docker Compose`. Confirm tests and HTTP smoke are green, and open **Verify the Day 2 port and image label**. It must show `127.0.0.1:8081` and your own image title. The container and smoke command still use port 8000. Keep the run link for your final handoff. |
| Day 3 | Set `STAGE = 3`. Save the controlled threshold regression and keep the red **Install and test** run where `pytest` catches it. Open one pull request from `workshop/yourname` into **your own `main`**. Repair the threshold, save the fix to the same branch, and request review in that PR. |

**Day 3 review checkpoint:** Get one useful comment from a peer or instructor in your PR, and reply there. Record the actual feedback and your response in the notebook’s `REVIEW.md` file cell. Set `Reviewer decision: accept` only after the reviewer accepts. Actions checks the saved line, not who reviewed your PR. Save to GitHub again and verify the final green run on the same PR.

If your repository shows no run, check that you committed to `workshop/…` in your own repo, the original workflow is present, and Actions is enabled. A Drive save or a screenshot of a Colab result does not prove a GitHub commit. The SHA is the commit ID you match between History and Actions. After opening your PR, a save can start both a branch push run and a pull-request run. Use the branch push run to match your commit, and the PR’s **Checks** tab to decide whether it is ready to merge.

## 5. Write your README and architecture

Start the README in Day 1 with the service purpose and an API example. In Day 2, add the runtime diagram and the Compose result. Finish the delivery diagram and evidence links in Day 3. These are parts of the same submission, not separate assignments.

On GitHub, switch to your **workshop branch**, open `README.md`, and select the pencil icon. Replace the starter README with your project version using the [copyable README template](templates/LEARNER_README.md). Use **Preview**, then **Commit changes** to the workshop branch. The README edit is a separate GitHub commit and does not require a separate notebook. Use the same editor to add one new Markdown file named `ARCHITECTURE.md` at the repository root. Start with the [architecture template](templates/LEARNER_ARCHITECTURE.md) and adapt it to your implementation. Do **not** overwrite the existing starter `README.md` in the instructor repository.

Document the **two views** of your project: the learner repository holds the source notebook and workflow; the Actions artifact holds the generated app, model, tests, and Docker files. You do not need to copy the generated files back into GitHub. In the diagram show the runtime request flow and the build/verification flow. Explain why validation, prediction, model loading, and settings are separate, and why a running app can return `503` when the model is not ready. No design tool needed.

## 6. Submit the project once

1. Return to the same Day 3 pull request into your own `main`. Do not open a second PR for submission. Confirm the final head SHA is green and review feedback is recorded. Merge only when both are true.
2. Open the green run for the merged `main` commit, then in **Releases → Draft a new release** choose **Choose a tag → Create new tag**, enter a new tag such as `v1.0.0` or `v1.0.1`, and set **Target** to `main`. The tag must start with `v` and have exactly three numbers separated by dots. Put words such as “training release” in **Release title**, not in the tag. Before publishing, confirm `main` still points to the exact green commit you intend to release. Publish the release. Do not move an old tag to hide a failed run.
3. In the tag's Actions run, check **Publish the checked image** and **Run published image in temporary staging**. Copy the image reference including `@sha256:…`, the run URL, and the tested commit SHA. If your account cannot publish to GHCR, use the instructor's approved fallback; do not pay, create a token, or switch visibility to get around the restriction.
4. From the successful Stage 3 run, download the `awlawiya-stage-3` artifact and keep it locally. The artifact contains the generated service; share the run link and attach the ZIP only if the instructor requests it.
5. Use the [evidence rubric and short example](RUBRIC.md) for a self-check. Fill the [final submission checklist and copyable handoff](SUBMISSION.md#copyable-handoff) and send **one** submission through the channel your instructor announces. Confirm the reviewer can open your private repo and evidence. Do not send passwords or tokens.

**Reference:** [GitHub template repositories](https://docs.github.com/en/repositories/creating-and-managing-repositories/creating-a-repository-from-a-template) · [Official Colab/GitHub notebook](https://github.com/googlecolab/colabtools/blob/main/notebooks/colab-github-demo.ipynb) · [Download an Actions artifact](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/download-workflow-artifacts)
