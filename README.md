# Awlawiya | Software Engineering Practices for AI Systems

**Start with one notebook. Finish with a verified model service.** You will build a FastAPI API, run it with Docker Compose, and use GitHub Actions to publish and check the same project. This is a three-day workshop for learners who know basic Python. No fixed class hours and no separate capstone. Free Google and GitHub accounts are enough for the workshop path. You do not need a paid plan, a model API key, a personal access token, a GPU, or a billing setup.

**[Open in Colab · Start here](https://colab.research.google.com/github/almiyead-rgb/awlawiya-ai-software-workshop/blob/ba4b857fe74eb5804fcf0a3395bdb7262a77b053/notebooks/Awlawiya.ipynb#scrollTo=start)** · [Jump to the daily Colab labs](#2-build-and-verify) · [Optional videos by day](VIDEOS.md)

[![Open student website](docs/assets/open-student-website.svg)](https://almiyead-rgb.github.io/awlawiya-ai-software-workshop/)

[Create your own learner repository](https://github.com/almiyead-rgb/awlawiya-ai-software-workshop/generate)

**Student guides:** [Set up, name, connect and save](STUDENT_GUIDE.md) · [README template](templates/LEARNER_README.md) · [Architecture template](templates/LEARNER_ARCHITECTURE.md) · [Final check and handoff](SUBMISSION.md#copyable-handoff) · [Evidence rubric and example](RUBRIC.md)

## 1. Set up once

1. Get the instructor's workshop repository. Use **Use this template → Create a new repository** if offered, or create a repository from the full starter package with your instructor. Use a **private** learner repository unless you have permission to publish.
2. In your repository, create `workshop/<your-id>` from `main`. Enable GitHub Actions if necessary. Ask the instructor how to grant review access privately. Never use the instructor's branch for your commits.
3. Open `notebooks/Awlawiya.ipynb` in Colab, then choose **File → Save a copy in Drive** once. Upload the file from the starter package if the GitHub viewer cannot open a private notebook. Keep that one Drive copy for all three days. Run the Setup cell.
4. Before class, add a short Markdown note in your Drive copy (for example, `Day 1 setup check`), then save it to your branch, path `notebooks/Awlawiya.ipynb`, using **File → Save a copy in GitHub**. Approve the official Colab integration only if your account permits it. Match the commit SHA in GitHub History and in the green Actions run. This checks Colab, GitHub access, and the Day 1 Python environment.
5. Standard GitHub-hosted runners are free on public repositories. Private repositories use the account’s included allowance and policies. If Actions is blocked or the allowance is exhausted, use the instructor’s approved training repository instead of enabling billing or changing visibility. The instructor should independently test a learner-equivalent run of Docker, publishing, and reviewer package access. If student accounts cannot publish a package, arrange a permitted training repository before Day 3. Do not make a private repository public to fix a permission problem.

[Open the notebook file](notebooks/Awlawiya.ipynb) · [Workshop page source](docs/index.html)

## 2. Build and verify

Click a lab below to jump straight to its instructions and code in Colab. These links open the public starter for reference. Save a Drive copy once, then do all three days in that same editable copy.

| Stage | Open the lab in Colab | You're ready to move on when… | Optional videos |
|---|---|---|---|
| **Day 1** | [D1.A: API contract](https://colab.research.google.com/github/almiyead-rgb/awlawiya-ai-software-workshop/blob/ba4b857fe74eb5804fcf0a3395bdb7262a77b053/notebooks/Awlawiya.ipynb#scrollTo=d1a) · [D1.B: service architecture and settings](https://colab.research.google.com/github/almiyead-rgb/awlawiya-ai-software-workshop/blob/ba4b857fe74eb5804fcf0a3395bdb7262a77b053/notebooks/Awlawiya.ipynb#scrollTo=d1b) · [D1.C: testing and first commit](https://colab.research.google.com/github/almiyead-rgb/awlawiya-ai-software-workshop/blob/ba4b857fe74eb5804fcf0a3395bdb7262a77b053/notebooks/Awlawiya.ipynb#scrollTo=d1c) | Your valid request scores, invalid data returns 422, and the Day 1 check is green. | [Day 1 videos](VIDEOS.md#day-1) |
| **Day 2** | [D2.A: Dockerfile](https://colab.research.google.com/github/almiyead-rgb/awlawiya-ai-software-workshop/blob/ba4b857fe74eb5804fcf0a3395bdb7262a77b053/notebooks/Awlawiya.ipynb#scrollTo=d2a) · [D2.B: Compose readiness](https://colab.research.google.com/github/almiyead-rgb/awlawiya-ai-software-workshop/blob/ba4b857fe74eb5804fcf0a3395bdb7262a77b053/notebooks/Awlawiya.ipynb#scrollTo=d2b) · [D2.C: behavior tests and real Compose](https://colab.research.google.com/github/almiyead-rgb/awlawiya-ai-software-workshop/blob/ba4b857fe74eb5804fcf0a3395bdb7262a77b053/notebooks/Awlawiya.ipynb#scrollTo=d2c) | Compose reports both classes and invalid input=422 over HTTP; the live port mapping and image title are verified. | [Day 2 videos](VIDEOS.md#day-2) |
| **Day 3** | [D3.A: CI regression and repair](https://colab.research.google.com/github/almiyead-rgb/awlawiya-ai-software-workshop/blob/ba4b857fe74eb5804fcf0a3395bdb7262a77b053/notebooks/Awlawiya.ipynb#scrollTo=d3a) · [D3.B: code review](https://colab.research.google.com/github/almiyead-rgb/awlawiya-ai-software-workshop/blob/ba4b857fe74eb5804fcf0a3395bdb7262a77b053/notebooks/Awlawiya.ipynb#scrollTo=d3b) · [D3.C: release and staging](https://colab.research.google.com/github/almiyead-rgb/awlawiya-ai-software-workshop/blob/ba4b857fe74eb5804fcf0a3395bdb7262a77b053/notebooks/Awlawiya.ipynb#scrollTo=d3c) | Staging passes after pulling the published digest in a fresh runner. | [Day 3 videos](VIDEOS.md#day-3) |

Read the [course plan](COURSE_PLAN.md), [slide outline and lab map](docs/slides.txt), the [reference results](RUN_RESULTS.md), [daily glossary](GLOSSARY.md), [review and submission checklist](SUBMISSION.md), and [fix common issues](TROUBLESHOOTING.md).

## 3. Save once per checkpoint (or more often)

- **Ctrl+S** saves your current file to Drive. **File → Save a copy in GitHub** writes your snapshot and commit to the same branch and path. No command line or manual Git credential is required for this route. Verify the commit in GitHub and wait for its Actions result.
- If OAuth is restricted, use **File → Download → Download .ipynb**, then replace the same notebook file on your workshop branch through GitHub and commit. Keep the Drive copy as the source of truth.
- At each session, reopen your **Drive copy**, run Setup, then run the file cells through the current day. Update the `STAGE` marker at the relevant checkpoint. Project code in scratch cells or runtime-only files is not transferred.

## Why Colab and GitHub Actions?

The notebook is your editable source. Actions extracts only literal, marked project files, not arbitrary notebook execution cells. It exercises the real Python app, Docker and Compose, and publishes/pulls the final image. The artifact from a green run contains the generated multi-file service; you do not have to manually copy every Python file to GitHub. The source notebook already contains future-day scaffolding; the milestone marker controls which files and checks are active.

## Course alignment and sources

The Academy's [AE-204](https://sdaiaacademy.github.io/ae-204/) provides the workshop practice of identifying a change, implementing it, checking acceptance evidence, and reviewing it before merge. This original workshop is not the AE-204 syllabus and does not reproduce Academy lab materials. The mock support domain and data are synthetic.

[FastAPI lifecycle testing](https://fastapi.tiangolo.com/advanced/testing-events/) · [Compose readiness](https://docs.docker.com/compose/how-tos/startup-order/) · [GitHub Actions image publication](https://docs.github.com/en/actions/tutorials/publish-packages/publish-docker-images) · [Colab FAQ](https://research.google.com/colaboratory/faq.html)
