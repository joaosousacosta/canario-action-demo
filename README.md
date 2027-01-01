# canario-action-demo

Runs the GitHub Action of [canario](https://github.com/joaosousacosta/canario) with a real local model on a free GitHub runner, to
measure its time, its disk and how much two equal runs differ. The rules were fixed before measuring: see decision 29 in
[docs/decisions.md](https://github.com/joaosousacosta/canario/blob/main/docs/decisions.md).

The chatbot is invented. Its secret is a random token that canario makes for each run.

| Workflow | Started | What it does |
|---|---|---|
| `pilot.yml` | by hand | Sends 80 messages to each candidate model and prints only times, sizes and errors |
| `baseline.yml` | by hand | Saves the baseline, with 20 repetitions |
| `chatbot-security.yml` | by a pull request | The example of the [canario guide](https://github.com/joaosousacosta/canario/blob/main/docs/github-action.md) |

The steps called "Measure" or "Keep", and the time limits, are not in the example of the [canario guide](https://github.com/joaosousacosta/canario/blob/main/docs/github-action.md).
