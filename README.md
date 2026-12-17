# TempoFit

TempoFit is a responsive, local-first workout planner and journal. It builds a repeatable strength and fitness template from a user's goal, experience, schedule, available equipment, and session length. People can mark sets, optionally record load and notes, log other movement, track weekly adherence, and export or erase their data.

**Live demo:** https://tempofit-demo.onrender.com  
**Source:** https://github.com/apatha12/TempoFit

## Run locally

TempoFit is a static site. No package install, API key, account, build step, or server-side database is needed.

```bash
python -m http.server 8000
```

Open `http://localhost:8000` in a browser. The default is an editable six-day experienced lifter profile (strength + muscle, full gym). Select **Edit my plan** to change it.

## What it does

- Generates two to six training days from transparent split templates.
- Selects movements by available equipment and focuses each session by training split.
- Adjusts suggested set and rep ranges by experience and goal.
- Tracks completed sets, optional load, a short note, and estimated logged tonnage.
- Logs additional activity minutes and shows a weekly dashboard and an eight-week session chart.
- Saves in the browser's `localStorage`; export to JSON or clear all saved data.
- Includes an adaptive weekly check-in based on goal progress. This is deterministic application logic, not an LLM or autonomous AI agent.
- Uses the CDC's general adult activity reference (150 moderate-intensity minutes per week and muscle-strengthening activity on at least two days) as context. The reference is optional and is not a personalized prescription.

## Technical design

| Area | Implementation |
|---|---|
| Interface | Semantic HTML, responsive CSS, vanilla JavaScript |
| Planner | Rule-based split templates, equipment-filtered movement catalog, goal/experience-based rep and set suggestions |
| Persistence | Versioned JSON record in browser `localStorage` |
| Progress | Calendar-week aggregation, adherence ratio, logged set count, optional rough tonnage estimate |
| Privacy | No account, analytics, backend API, model call, or third-party JavaScript. Personal logs stay in the current browser. |
| Hosting | Render static site from this repository; no server runtime required |

### Data model

The key `tempofit.v1` stores a profile, a chronological session array, and a movement array. A workout stores its completion timestamp, selected template name, completed set count, optional estimated tonnage, and an optional short note. A movement entry stores minutes, activity label, and timestamp. Input lengths are capped in the interface; all user-entered text is escaped before it is rendered as HTML.

### Planning logic

The selected days map to a split: full-body sessions (2–3 days), upper/lower (4), a five-day mixed split, or a push/pull/legs cycle (6). Movements are selected from a small catalog using available equipment, then filtered to avoid repeating the same muscle focus in one session. The time preference caps the number of movements. The app suggests ranges; users decide whether a session is appropriate, and it never increases a load automatically.

## Verification

The project guide records the completed UI smoke checks, deployment result, and limitations. Those checks cover profile changes, plan generation, set logging, weekly goal updates, movement logging, export, clear-data, and mobile layout. The coaching rules are examples of transparent, testable product logic; they are not clinically validated recommendations.

## Safety and limitations

TempoFit is for general fitness planning and record-keeping, not medical assessment or physical therapy. The included routine examples are a starting template, not a prescription. Choose appropriate movements and loads, allow recovery, and stop for sharp pain. Consult a qualified professional if you have a health concern or need an individualized program. The CDC activity reference is explained in the app and linked in its privacy and safety panel.

This portfolio implementation was built collaboratively with ChatGPT/Codex. The developer should review the code, customize the catalog and interface, and be prepared to explain its decisions and trade-offs.

## License

MIT. See [LICENSE](LICENSE).
