# Awlawiya

Awlawiya is a small API that suggests a priority for a support ticket. The answer is `normal` or `high`.

The data is fake (synthetic) and the model is already trained, so I did not train anything. The API only suggests a priority. It does not change, assign or close tickets.

## What goes in and what comes out

A ticket has 3 inputs:

- `hours_open`: a number from 0 to 720
- `followups`: a whole number from 0 to 30
- `service_interrupted`: true or false

The API gives back 3 things:

- `priority`: normal or high
- `score`: a number between 0 and 1
- `model_version`: the version of the model file

The rule is simple: if the score is 0.5 or more, the priority is `high`. If not, it is `normal`.

## Example

Request:

```json
{"hours_open": 2, "followups": 0, "service_interrupted": false}
```

Result (status 200):

```json
{"priority": "normal", "score": 0.004084, "model_version": "synthetic-lr-v1"}
```

## The routes

- `POST /v1/predict` gives the priority for a ticket.
- `GET /health` checks that the app is on. It is always 200.
- `GET /ready` checks that the model is loaded. It is 200 if yes and 503 if no.
- `GET /openapi.json` describes the API.

## What I did in Day 1

### D1.A - The contract

I looked at `TicketRequest` in `app/main.py`. It has 3 rules, one for each input. `followups` has to be a whole number, so a string like `"0"` and a number like `0.5` are both rejected with 422. `hours_open` can have decimals because hours can be part of an hour.

### D1.B - How a request moves

A request goes through 3 files:

1. `app/main.py` checks the data.
2. `app/domain.py` decides normal or high using the 0.5 rule.
3. `app/model_adapter.py` calculates the score from the model file.

`app/settings.py` picks the model file. To use a different model I only change `MODEL_PATH`.

If the model file is missing, the app does not crash. `/health` still says 200 because the app is on. `/ready` says 503 because the model is not loaded. A valid prediction request also gives 503, so the API never makes up a priority.

### D1.C - Tests

There were 7 tests at the start. I added one more bad ticket to `tests/test_api.py`: `followups` = 0.5. The API must reject it with 422 because a follow-up count has to be a whole number. Now there are 8 tests and all of them pass.

The demo in D1.C shows 3 results:

- 200 for a good ticket (normal)
- 422 for a bad ticket
- 503 when the model is missing

## How to run the tests

Open the notebook, go to D1.C and run the test cell. It should say `8 passed`.

## Evidence

- Green Actions run for Day 1 (commit 08fd6ff, 8 tests passed): https://github.com/el-yuyu/awlawiya-YousefAlhamza-Sdaia/actions/runs/49149864780
