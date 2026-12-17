# TempoFit — build and project guide

**Portfolio project:** adaptive workout planning and local-first goal tracking  
**Author:** Arya Pathak  
**Stack:** HTML, CSS, vanilla JavaScript, browser `localStorage`, Python `unittest` for static project checks, GitHub Actions, Render Static Sites  
**LLM usage:** ChatGPT/Codex assisted the brainstorm, code, and documentation. TempoFit itself makes no model/API call; its recommendation and check-in logic is deterministic and explainable.

## 1. Brainstorming and scope

The product idea came from a practical need: a plan is useful only if it fits someone's schedule and equipment, and a goal is easier to follow when progress is visible. The project was scoped as a small personal training companion instead of an account-based fitness social network.

### Product questions

1. What inputs change the plan in a meaningful way? Goal, experience, available days, equipment, session length, and a weekly session target.
2. What should someone be able to record? Completed working sets, optional load and a short note, plus optional minutes of other activity.
3. How can the user see whether a goal is being met? A weekly session counter, adherence percentage, calendar, movement minutes, an eight-week history chart, and a short rule-based check-in.
4. What data does the feature actually need to send to a server? None. This can be a static app and keep workout details in the user's own browser.
5. Should this call an LLM? No. Template selection, aggregation, and reminders are better expressed as small inspectable rules. Adding an LLM would introduce privacy, accuracy, and cost without improving these core tasks.

### MVP requirements

- Responsive dashboard with today's workout, next-step buttons, and weekly progress.
- Editable profile, with a plan that updates for 2–6 days, 4 equipment choices, 5 goals, experience level, and session duration.
- Exercise list with set, rep, and rest suggestions.
- Session logger with per-set completion, optional load, and optional note.
- Activity-minute log, weekly summaries, history, JSON export, and clear-data action.
- Explainable, appropriately cautious general fitness language; no medical assessment or false AI claims.

## 2. User flow and interface

1. Open Overview and inspect the default editable example profile.
2. Choose **Edit my plan** to set a goal, experience, days, equipment, target, and session length.
3. Open **My plan** to review the generated split and movement suggestions.
4. Start one workout, tap a set when it is complete, optionally add a load and note, and finish.
5. Review the updated weekly target on Overview or open **Progress** and **Workout log**.
6. Log non-workout movement, export a JSON copy, or clear local data at any time.

Visual direction: calm, editorial dashboard; deep evergreen/navy sidebar; muted lime highlights; warm paper background; clear type sizes; rounded cards; simple symbols; mobile navigation that collapses to a drawer. UI state labels and actions are text based so information is not conveyed by color alone.

## 3. Plan generation and computer-science concepts

### Inputs and rule pipeline

```text
profile → split template → movement catalog → equipment filter → time cap → plan cards
```

- Day count chooses a split: full-body A/B for 2 days, full-body rotation for 3, upper/lower for 4, mixed five-day plan, or a push/pull/legs rotation for 6.
- Split label maps to a movement group. Movement metadata carries the gear required, muscle emphasis, and compound/accessory role.
- Available equipment is preferred; fallback choices are ranked to keep the plan usable with a smaller setup.
- A per-session seen-muscle set reduces repeated emphasis. A time setting caps the number of exercises.
- Goal chooses a suggested rep range; experience and movement type choose working set count. The UI labels these as suggestions.
- A completion percentage is `min(100, sessions logged this week / weekly target × 100)`.
- Dates are grouped by the local Monday-to-Sunday calendar week; the chart aggregates eight weekly windows.
- The coach message is a small decision tree based on remaining sessions and days left. It never recommends doubling a session to “make up” missed work.

These choices demonstrate deterministic algorithms, filtering/ranking, state modeling, date aggregation, responsive UI design, input validation, HTML escaping, and privacy-aware data handling. The plan is not medical advice and is not clinically validated.

## 4. Data and privacy design

`tempofit.v1` in browser `localStorage` holds one JSON object:

- `profile`: goal, experience, days, equipment, weekly target, session length.
- `sessions[]`: template name, timestamp, marked set count, optional rough volume estimate, and short note.
- `movement[]`: activity label, minutes, timestamp.

Logs are kept in the current browser profile. The app has no backend route, server-side database, account, model key, analytics SDK, external JavaScript, or network request for these values. Use the JSON export for a backup before clearing storage or switching browsers. Browser storage is not encrypted, and clearing browser data removes the entries. A hosted static demo may still receive ordinary web request metadata at the host; workout content is not submitted with an HTTP form or API request.

Text entered by users is escaped before insertion into HTML. Movement duration is checked against 1–300 whole minutes. Set loads are optional nonnegative numeric inputs. The application asks for confirmation before destructive clear/discard actions.

## 5. Step-by-step implementation

1. **Define the boundary.** Keep the first version static. Do not request names, email, weight, diagnoses, injury history, or API credentials.
2. **Model the profile and log.** Use a versioned key (`tempofit.v1`) to make stored-data changes identifiable.
3. **Create a small movement catalog.** Annotate each movement with equipment, emphasis, and compound/accessory type; add alternatives for home equipment.
4. **Write the planner rules.** Map day count to a split; filter for gear; select distinct muscle emphases; apply time caps and suggested set/rep ranges.
5. **Build the interface.** Use semantic HTML for navigation, forms, dialogs, and buttons. Style desktop cards and a mobile sidebar drawer in CSS.
6. **Connect the state.** Read initial browser storage, render the current view, update the state on form actions, and serialize after each saved change.
7. **Track sessions.** Capture the selected template, per-set toggles, optional load, note, timestamp, number of completed sets, and an approximate volume figure.
8. **Calculate goal progress.** Aggregate entries between the local week's Monday and the next Monday; derive weekly goal percentage and display recent history.
9. **Add user controls.** Export the complete state as a downloadable JSON file; make clearing data explicit and confirmed.
10. **Review privacy and accessibility.** Remove external fonts and scripts, escape user text, keep visible labels, add accessible dialog and navigation names, and check narrow layouts.
11. **Run project checks.** Check JavaScript syntax and execute the project `unittest` suite; manually smoke test the profile, generated plan, set log, movement goal, export and clear actions.
12. **Publish the repository and static demo.** Push the source and guide to a public GitHub repository, then create the Render Static Site from `render.yaml`. No service key or paid compute is required by the app.

## 6. Technologies and model transparency

| Component | Used for |
|---|---|
| HTML5 | Main page structure, forms, dialogs, navigation landmarks |
| CSS | Responsive visual system, dashboard layout, mobile drawer, state cues |
| JavaScript (ES2020+) | Plan generation, event handling, browser persistence, calendar math, export |
| `localStorage` / `Blob` / object URL | Local persistence and portable user-controlled export |
| Python standard library `unittest` | Static project contract checks |
| Node.js `--check` | JavaScript syntax validation |
| GitHub Actions | Repeatable syntax and project checks on pushes and pull requests |
| Render Static Site | Public delivery of static files; no application server |
| ChatGPT/Codex | Collaborated on ideation, implementation and the guide |

No runtime LLM, vector database, embeddings, tool-calling agent, or external API is used. This is intentional: the feature set is rule based. An advanced follow-up could add an opt-in coach that reasons over a user's own exported or locally held history, but only with explicit consent, evidence-backed suggestions, human confirmation, and no diagnosis or medical claims.

## 7. Validation and results

### Automated checks

- `node --check app.js` — JavaScript syntax check.
- `python -m unittest discover -s tests -v` — static checks for local assets, required profile inputs, persistence/export/delete hooks, accessibility/mobile hooks, and no accidental remote runtime/API call.
- HTML parser check — confirms the page markup is parseable.

These checks inspect the project contract and syntax; they do not prove that a fitness plan is effective or medically appropriate.

### Manual smoke-test matrix

| Flow | Expected result |
|---|---|
| Change to four days and dumbbells | Plan changes to four sessions and chooses dumbbell-compatible movements |
| Mark a set, enter load, finish | Workout is saved with a completed set and appears in the log |
| Log a 20-minute activity | Weekly movement counter increases by 20 minutes |
| Export | Browser downloads a dated JSON file containing the profile and logs |
| Clear | Confirmation appears; accepted action clears prior entries and resets profile |
| Narrow viewport | Layout fits a phone-width screen with collapsible navigation |
| Load privacy panel | It explains browser storage and the absence of a runtime model call |

### Observed results

At the time the guide was built, the syntax, 5 project checks, and HTML parsing all passed. A browser-based pass is recorded below after deployment verification; no training-outcome or user-study results are claimed.

## 8. Running and hosting

### Local

```bash
cd TempoFit
python -m http.server 8000
```

Open `http://localhost:8000`. Any static web server can serve the folder; the Python command is just a convenient local preview.

### Render

The `render.yaml` blueprint describes a free static site that serves this repository root. In Render choose **New → Blueprint**, enter the public GitHub repository URL, review the `tempofit-demo` static service, and deploy. If the default domain is available, the public URL will be `https://tempofit-demo.onrender.com`. Static sites do not need a free compute instance to wake up after idle.

## 9. Limitations and next steps

- Split selection is template driven and may not fit every person's schedule, needs, or equipment.
- An entered load contributes to an approximate volume estimate using the lower end of the rep range; it is not a precise strength metric.
- Local storage is per browser/device and can be erased by browser cleanup. The JSON download is the portability mechanism.
- The 150-minute adult activity reference is not right for every person or every goal. Some movement is beneficial; the app should never frame a shortfall as failure.
- No live AI, user research, clinical review, or long-term training-effectiveness study is included.

Possible extensions: a user-approved calendar schedule; a weekly plan adherence reminder; configurable session templates; an accessible chart with a text data table; import/restore for the exported JSON with schema validation; versioned tests for date boundaries and equipment alternatives; and an opt-in coach workflow with deterministic constraints, retrieval from reviewed fitness references, explicit user approval, and robust evaluation.

## 10. References

- CDC, [Adult Activity: An Overview](https://www.cdc.gov/physical-activity-basics/guidelines/adults.html). General U.S. adult activity guidance; reviewed December 20, 2023.
- CDC, [What Counts as Physical Activity for Adults](https://www.cdc.gov/physical-activity-basics/adding-adults/what-counts.html). Examples of aerobic and strengthening activity.

---

**Portfolio honesty note:** TempoFit demonstrates frontend engineering, deterministic planning logic, state management, responsive UI design, testing, privacy trade-offs, and data export. It is not an AI-agent project. The README and LinkedIn copy should make that distinction clear.


## Deployment and observed smoke test (December 17, 2026)

The public repository is https://github.com/apatha12/TempoFit and the Render demo is https://tempofit-demo.onrender.com. The hosted app was checked for profile edits and four-day dumbbell plan generation; set, load and note logging; weekly goal progress and workout history; activity-minute tracking; JSON export; and confirmed clearing of temporary test data. These flows worked as expected. The temporary entries were cleared after testing. The narrow-phone layout was not visually verified. Local JavaScript syntax validation and all five Python static project checks passed. These checks do not evaluate clinical suitability or workout outcomes.
