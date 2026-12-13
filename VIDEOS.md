# Optional videos by day

Use these videos when you want another explanation. They are not assignments. Follow the [student guide](STUDENT_GUIDE.md) and work in the same Colab notebook. Do not set up the other projects, accounts, or software shown in the videos.

[Day 1](#day-1) · [Day 2](#day-2) · [Day 3](#day-3) · [Student website](https://almiyead-rgb.github.io/awlawiya-ai-software-workshop/#videos)

<!-- Keep this list in sync with the Optional videos section on docs/index.html. -->

## Day 1

**Build the model API.** Set up your workspace, then learn how the API accepts a ticket and how to test the response.

| When | YouTube | Watch | How it helps |
| --- | --- | --- | --- |
| Setup | [Create from a template · iO Technology](https://www.youtube.com/watch?v=zCKwIApdNXw&t=123s) (English) | 2:03–3:05 | Use the Awlawiya template rather than an empty repository. |
| Setup | [Create a GitHub branch · AyyazTech](https://www.youtube.com/watch?v=Wbz8zM_5iCc&t=48s) (English) | 0:48–2:30 | Create your workshop branch from main in the browser. |
| D1.A | [REST API fundamentals · Postman](https://www.youtube.com/watch?v=PfujVETI-i4&t=78s) (English) | 1:18–3:10 | Compare GET with POST, then relate each to the Awlawiya routes. |
| D1.A | [FastAPI request body and Pydantic · Code With D](https://www.youtube.com/watch?v=z4w3TAmTS2E&t=51s) (Arabic) | 0:51–5:45 · **Start here** | Connect JSON and validation to the three fields in your ticket request. |
| D1.B | [Separate rules from HTTP · ArjanCodes](https://www.youtube.com/watch?v=FXwBWS4qDAA&t=191s) (English) | 3:11–4:25 | See why the priority rule belongs outside the HTTP route. |
| D1.C | [FastAPI testing with TestClient · Analytics Vidhya](https://www.youtube.com/watch?v=u6wrTOuHwGk&t=92s) (English) | 1:32–3:24 · **Start here** | Compare a valid response with a validation failure. Use the Awlawiya tests, not the sample API key. |
| Save | [Save a Colab notebook to GitHub · Adrian Dolinay](https://www.youtube.com/watch?v=uBY06NpnLcs&t=11s) (English) | 0:11–1:07 | Use Save a copy in GitHub for the commit. Keep editing your same Drive copy. |

## Day 2

**Package and verify the service.** Package the existing service, trace readiness, and read the real container check in GitHub Actions.

| When | YouTube | Watch | How it helps |
| --- | --- | --- | --- |
| D2.A | [Docker basic terms · Expert Devs](https://www.youtube.com/watch?v=Cu42b_hjHfs&t=1179s) (Arabic) | 19:39–22:07 | Distinguish the Dockerfile, the image, and a running container. Stop before installation. |
| D2.A | [Read a Dockerfile · LearnThatStack](https://www.youtube.com/watch?v=ObhdD49AEYw&t=494s) (English) | 8:14–11:10 · **Start here** | Separate build instructions from the process that starts at runtime. |
| D2.B | [Docker host and container ports · TechWorld with Nana](https://www.youtube.com/watch?v=xGn7cFR3ARU&t=608s) (English) | From 10:08 | Connect the port mapping to Awlawiya: host 8081, container 8000. |
| D2.B | [Docker Compose basics · DevOps with David](https://www.youtube.com/watch?v=-FUZCvUecn8&t=217s) (Arabic) | 3:37–8:26 | Read a Compose file, then find the api and smoke services in your lab. |
| D2.B | [Health checks and startup order · WittCode](https://www.youtube.com/watch?v=pCY6khpKqM4&t=129s) (English) | 2:09–3:54 · **Start here** | See why running is not the same as ready. Trace /ready in the Awlawiya example. |
| D2.C | [Parameterize tests with pytest · ProgrammingKnowledge](https://www.youtube.com/watch?v=7qMhuVGqGY4) (English) | Focused tutorial | Use one test for several model-file cases rather than duplicating test code. |
| D2.C | [Check a workflow run · GitHub](https://www.youtube.com/watch?v=BQrohJ3PT7I&t=376s) (English) | 6:16–7:26 | In your run, find Run Compose acceptance and Verify the Day 2 port and image label. |

## Day 3

**Review, release, and submit.** Find and repair a controlled regression, get real review, and verify the exact image you release.

| When | YouTube | Watch | How it helps |
| --- | --- | --- | --- |
| D3.A | [GitHub Actions basics · Infra Inspector with Alaa](https://www.youtube.com/watch?v=iUrQWj-S2iE) (Arabic) | 0:00–5:15 | Identify the event, job, and step before you add the compile step. Skip the deployment example. |
| D3.A | [Open a pull request · GitHub](https://www.youtube.com/watch?v=nCKdihvneS0&t=59s) (English) | 0:59–2:27 | Open one PR from your workshop branch into your own main. |
| D3.A | [Read a red run and its repair · DevOps Simplified](https://www.youtube.com/watch?v=1CbWE8CNlfc&t=390s) (English) | 6:30–8:13 · **Start here** | Read the failing test in the matching run. Use the Awlawiya lab instead of the video’s lab scripts. |
| D3.B | [Ruff: linting and formatting · Corey Schafer](https://www.youtube.com/watch?v=828S-DMQog8) (English) | Check and format examples | Read the lint and formatting results. The workshop already supplies the checks. |
| D3.B | [Static type checks with mypy · Haseeb Kamal](https://www.youtube.com/watch?v=_n22NZwAyo0&t=77s) (English) | 1:17–2:10 | See which type mistakes a check can catch without running the app. |
| D3.B | [Review a pull request · CoderDave](https://www.youtube.com/watch?v=lSnbOtw4izI&t=133s) (English) | 2:13–3:55 | Get and respond to real feedback before recording acceptance in REVIEW.md. |
| D3.C | [Create a GitHub release · JOSHUA](https://www.youtube.com/watch?v=5Rh1VlJColQ&t=17s) (English) | 0:17 through Publish (2:28) · **Start here** | After the green main run, create a new tag such as v1.0.0 for that commit. |
| D3.C | [What is an image digest? · Marco Lenzo](https://www.youtube.com/watch?v=x_45c58BRZ0&t=167s) (English) | 2:47–4:47 | Copy the exact @sha256 digest and match it to the successful temporary staging run. |
