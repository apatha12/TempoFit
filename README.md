# TempoFit

A responsive, local-first workout planner and training journal. TempoFit turns a goal, schedule, experience level, equipment, and session length into a flexible plan, then helps track sessions and activity.

- **Live app:** https://tempofit-demo.onrender.com
- **Source:** https://github.com/apatha12/TempoFit
- **Project guide:** [TempoFit_Project_Guide.pdf](TempoFit_Project_Guide.pdf)

## Features

- Generate a 2–6 day workout split from an editable profile.
- Filter suggested movements by equipment and session duration.
- Log sets, optional load and notes, and other activity minutes.
- Track weekly targets, adherence, a calendar, and recent history.
- Store entries in this browser; export a JSON backup or clear saved data.

## Run locally

No dependencies, API key, account, or backend are required. From the project folder run:

```bash
python -m http.server 8000
```

Open http://localhost:8000. Choose **Edit my plan** to customize the example profile.

## Technical design

HTML5, responsive CSS, vanilla JavaScript, browser localStorage, Blob/object URL export, Python unittest checks, Node syntax validation, GitHub Actions, and Render Static Site. The planner uses deterministic split templates, equipment filters, and goal/experience-based suggestions. Progress uses calendar-week aggregation and derived adherence metrics.

**AI transparency:** ChatGPT/Codex assisted development and documentation. The app does not make runtime LLM calls or use an autonomous agent; the plan and weekly check-in use explainable rules.

## Verification

Automated checks passed: `node --check app.js` and all five Python project checks. On the hosted app I verified profile edits and plan generation, set/load/note logging, weekly progress and history, movement-minute tracking, JSON export, and clearing the temporary test data. A narrow-phone visual review has not been completed. These checks do not establish fitness effectiveness or clinical suitability.

## Privacy and safety

No account, analytics, model API, or app backend. Workout entries stay in the current browser's localStorage and are not synchronized or encrypted. Hosted pages may still generate ordinary web request metadata. TempoFit is general fitness planning and record-keeping, not medical advice or a personalized prescription.

## Portfolio summary

Designed and built a local-first workout planner with deterministic plan generation, equipment-aware movement selection, workout and activity tracking, privacy-aware browser storage, JSON portability, automated checks, and static deployment.

MIT license.
