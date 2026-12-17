"""Create the shareable TempoFit project guide as a PDF."""
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    BaseDocTemplate, Frame, PageBreak, PageTemplate, Paragraph, Spacer,
    Table, TableStyle, KeepTogether, HRFlowable,
)


ROOT = Path(__file__).resolve().parent
OUT = ROOT / "TempoFit_Project_Guide.pdf"
pdfmetrics.registerFont(TTFont("DV", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"))
pdfmetrics.registerFont(TTFont("DVB", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"))

INK = colors.HexColor("#17262c")
NAVY = colors.HexColor("#142329")
MUTED = colors.HexColor("#687873")
LIME = colors.HexColor("#d8f36a")
GREEN = colors.HexColor("#5c7548")
PALE = colors.HexColor("#f1f5e8")
PAPER = colors.HexColor("#f7f8f5")
LINE = colors.HexColor("#e5eae4")
WHITE = colors.white


class TempoDoc(BaseDocTemplate):
    def __init__(self, filename):
        super().__init__(str(filename), pagesize=letter, leftMargin=54, rightMargin=54,
                         topMargin=57, bottomMargin=48, title="TempoFit — Build and Project Guide",
                         author="Arya Pathak")
        frame = Frame(self.leftMargin, self.bottomMargin, self.width, self.height, id="main")
        self.addPageTemplates([PageTemplate(id="all", frames=frame, onPage=self.paint_page)])

    def paint_page(self, canvas, doc):
        canvas.saveState()
        w, h = letter
        canvas.setFillColor(PAPER)
        canvas.rect(0, 0, w, h, fill=1, stroke=0)
        if doc.page > 1:
            canvas.setFillColor(INK)
            canvas.setFont("DVB", 8)
            canvas.drawString(54, h - 34, "TEMPOFIT")
            canvas.setFillColor(MUTED)
            canvas.setFont("DV", 7)
            canvas.drawRightString(w - 54, h - 34, "PROJECT GUIDE  /  DECEMBER 2026")
            canvas.setStrokeColor(LINE)
            canvas.line(54, h - 42, w - 54, h - 42)
        canvas.setStrokeColor(LINE)
        canvas.line(54, 34, w - 54, 34)
        canvas.setFillColor(MUTED)
        canvas.setFont("DV", 7)
        canvas.drawString(54, 21, "Arya Pathak  ·  HTML · CSS · JavaScript · local-first design")
        canvas.drawRightString(w - 54, 21, f"{doc.page:02d}")
        canvas.restoreState()


styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name="CoverEyebrow", fontName="DVB", fontSize=8, leading=11,
                          textColor=LIME, spaceAfter=10, tracking=1.5))
styles.add(ParagraphStyle(name="CoverTitle", fontName="DVB", fontSize=35, leading=39,
                          textColor=WHITE, spaceAfter=10))
styles.add(ParagraphStyle(name="CoverText", fontName="DV", fontSize=10, leading=16,
                          textColor=colors.HexColor("#d5dfd9")))
styles.add(ParagraphStyle(name="Section", fontName="DVB", fontSize=19, leading=23,
                          textColor=INK, spaceBefore=2, spaceAfter=11))
styles.add(ParagraphStyle(name="Sub", fontName="DVB", fontSize=11, leading=15,
                          textColor=INK, spaceBefore=8, spaceAfter=5))
styles.add(ParagraphStyle(name="Body2", fontName="DV", fontSize=8.3, leading=12.6,
                          textColor=INK, spaceAfter=6))
styles.add(ParagraphStyle(name="Small", fontName="DV", fontSize=7.2, leading=10.2,
                          textColor=MUTED, spaceAfter=3))
styles.add(ParagraphStyle(name="TableHead", fontName="DVB", fontSize=7.4, leading=10,
                          textColor=WHITE))
styles.add(ParagraphStyle(name="TableCell", fontName="DV", fontSize=7.2, leading=10,
                          textColor=INK))
styles.add(ParagraphStyle(name="TableBold", fontName="DVB", fontSize=7.2, leading=10,
                          textColor=INK))
styles.add(ParagraphStyle(name="Callout", fontName="DV", fontSize=8.2, leading=12,
                          textColor=GREEN, leftIndent=2, rightIndent=2))
styles.add(ParagraphStyle(name="BigStat", fontName="DVB", fontSize=22, leading=25,
                          textColor=INK, alignment=TA_CENTER))
styles.add(ParagraphStyle(name="StatLabel", fontName="DV", fontSize=7, leading=10,
                          textColor=MUTED, alignment=TA_CENTER))


def P(text, style="Body2"):
    return Paragraph(text, styles[style])


def bullets(items):
    return [Paragraph(f'<font color="#71894f">●</font>&nbsp;&nbsp;{x}', styles["Body2"]) for x in items]


def table(rows, widths, header=True, padd=7):
    cooked=[]
    for ri,row in enumerate(rows):
        cooked.append([Paragraph(str(cell), styles["TableHead"] if header and ri==0 else styles["TableCell"]) for cell in row])
    t=Table(cooked, colWidths=widths, repeatRows=1 if header else 0, hAlign="LEFT")
    cmds=[("VALIGN",(0,0),(-1,-1),"TOP"),("LEFTPADDING",(0,0),(-1,-1),padd),("RIGHTPADDING",(0,0),(-1,-1),padd),("TOPPADDING",(0,0),(-1,-1),padd),("BOTTOMPADDING",(0,0),(-1,-1),padd),("GRID",(0,0),(-1,-1),.35,LINE)]
    if header:
        cmds += [("BACKGROUND",(0,0),(-1,0),NAVY)]
        if len(rows)>1:cmds += [("ROWBACKGROUNDS",(0,1),(-1,-1),[WHITE,colors.HexColor("#fbfcf9")])]
    else:cmds += [("ROWBACKGROUNDS",(0,0),(-1,-1),[WHITE,colors.HexColor("#fbfcf9")])]
    t.setStyle(TableStyle(cmds));return t


def card(flowables, bg=WHITE, pad=14, border=LINE):
    t=Table([[flowables]], colWidths=[504])
    t.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,-1),bg),("BOX",(0,0),(-1,-1),.45,border),("LEFTPADDING",(0,0),(-1,-1),pad),("RIGHTPADDING",(0,0),(-1,-1),pad),("TOPPADDING",(0,0),(-1,-1),pad),("BOTTOMPADDING",(0,0),(-1,-1),pad)]))
    return t


def build():
    doc=TempoDoc(OUT)
    story=[]
    # Cover
    hero=Table([[[
        P("TRAIN WITH INTENTION · PORTFOLIO PROJECT", "CoverEyebrow"),
        P("TempoFit", "CoverTitle"),
        P("A thoughtful workout planner and local-first training journal.", "CoverText"),
        Spacer(1,16),
        P("Build a plan that fits your days and equipment. Log each session. See the work add up.", "CoverText"),
    ]]],colWidths=[504])
    hero.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,-1),NAVY),("BOX",(0,0),(-1,-1),0,NAVY),("LEFTPADDING",(0,0),(-1,-1),26),("RIGHTPADDING",(0,0),(-1,-1),26),("TOPPADDING",(0,0),(-1,-1),27),("BOTTOMPADDING",(0,0),(-1,-1),27)]))
    story += [Spacer(1,64),hero,Spacer(1,17)]
    stats=Table([[P("6", "BigStat"),P("4", "BigStat"),P("0", "BigStat")],[P("profile inputs", "StatLabel"),P("equipment modes", "StatLabel"),P("runtime LLM calls", "StatLabel")]],colWidths=[168]*3)
    stats.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,-1),WHITE),("BOX",(0,0),(-1,-1),.5,LINE),("INNERGRID",(0,0),(-1,-1),.35,LINE),("TOPPADDING",(0,0),(-1,-1),11),("BOTTOMPADDING",(0,0),(-1,-1),8)]))
    story += [stats,Spacer(1,17),P("THE PROJECT", "Sub"),P("TempoFit turns a fitness goal into a reviewable weekly plan, and turns workouts into a private, portable journal. Its interface brings together requirements thinking, deterministic planning rules, browser state, data visualization, input handling, accessibility, and privacy trade-offs.")]
    story += [card([P("<b>Model transparency</b> &nbsp; ChatGPT/Codex assisted project brainstorming, implementation and documentation. The app itself uses transparent JavaScript rules; no LLM, vector database, cloud data store or external API is called.","Callout")],PALE),PageBreak()]

    # Brainstorm & requirements
    story += [P("01 · From an idea to a useful first version","Section"),P("A workout schedule can be technically correct but still hard to follow if it ignores someone's time, equipment or ability to see progress. The product question was: how might a small app make a routine adjustable and make follow-through visible without collecting unnecessary personal data?"),P("Brainstorming decisions","Sub")]
    story += bullets(["Ask for only the profile choices needed to create a plan: goal, experience, days available, equipment, target sessions and session length.","Make the recommendation inspectable: show the split and the exercise, set, rep and rest suggestions instead of presenting a black-box answer.","Track a workout at set level, but keep load and notes optional so a person can log at the detail level that works for them.","Count weekly consistency and other movement, then explain progress in a non-punitive way.","Avoid a server and a runtime LLM. The MVP needs deterministic templates, not an external model or remote personal-data store."])
    story += [P("MVP acceptance criteria","Sub")]
    story += [table([["Need","Acceptance signal"],["Personalized plan","Profile changes visibly change the split, movement choices or session size."],["Actionable guidance","Plan cards show movement, sets, reps and suggested rest."],["Goal tracking","Completing a session updates week count, percentage, calendar and history."],["User control","Movement can be logged; JSON export and confirmed delete are available."],["Privacy and access","App works as a static site; user text is escaped; controls have labels; phone layout is usable."],["Honest AI claims","The interface and README say rule-based; no runtime model call is claimed."]],[139,365])]
    story += [Spacer(1,12),card([P("<b>Product principle:</b> a missed workout is a scheduling signal, not a reason to prescribe extra work. TempoFit checks how many sessions remain and suggests choosing a manageable next day.","Callout")],PALE),PageBreak()]

    # Design/CS
    story += [P("02 · How the planner works","Section"),P("The app generates a small routine using a predictable pipeline. Each step is simple to test and explain.")]
    flow=Table([[P("PROFILE", "TableBold"),P("SPLIT TEMPLATE", "TableBold"),P("GEAR FILTER", "TableBold"),P("PLAN CARDS", "TableBold")],[P("goal · days · level · time","Small"),P("2–6-day routine","Small"),P("catalog alternatives","Small"),P("sets · reps · rest","Small")]],colWidths=[126]*4)
    flow.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,0),PALE),("BOX",(0,0),(-1,-1),.5,LINE),("INNERGRID",(0,0),(-1,-1),.4,LINE),("ALIGN",(0,0),(-1,-1),"CENTER"),("TOPPADDING",(0,0),(-1,-1),9),("BOTTOMPADDING",(0,0),(-1,-1),8)]))
    story += [flow,Spacer(1,10),P("Rule outline","Sub")]
    story += [table([["Step","Rule"],["1 · Split","2–3 days use full-body templates; 4 days use upper/lower; 5 days use a mixed split; 6 days cycle push/pull/legs."],["2 · Focus","Map each label to the movement catalog's focus group. Reduce repeated muscle emphasis within a session."],["3 · Equipment","Prefer movements tagged for the selected equipment; sort safe generic alternatives where a direct match is missing."],["4 · Time","Cap exercise count by session length so shorter sessions show fewer movements."],["5 · Guidance","Goal selects a suggested rep range. Experience and compound/accessory tag select a modest set count."],["6 · Feedback","Aggregate completed sessions inside the local Monday–Sunday week. Clamp adherence between 0% and 100%."],["7 · Check-in","Use remaining goal sessions and days in the week for a deterministic nudge. Never auto-add load or recommend catch-up doubling."]],[90,414])]
    story += [P("Concepts demonstrated","Sub"),P("Input-driven algorithm design · catalog metadata and filtering · state and event modeling · date-window aggregation · derived metrics · safe DOM rendering · browser storage schema/versioning · portable serialization · responsive interaction design · CI checks."),card([P("<b>Limit:</b> a good software implementation does not prove a workout is appropriate for every body. Templates are general examples, not clinical guidance or a personalized exercise prescription.","Callout")],PALE),PageBreak()]

    # Technical and implementation
    story += [P("03 · Build process and technology","Section"),P("Step-by-step implementation sequence","Sub")]
    steps=[("01","Bounded the scope","Static web app; no email, diagnosis, health profile, API key or account."),("02","Defined the schema","Versioned local record: profile, completed session entries and movement-minute entries."),("03","Built movement metadata","Tag each choice with available gear, muscle emphasis and compound/accessory role."),("04","Wrote the plan rules","Translate schedule into split, filter choices by gear, avoid repeated emphasis, and cap movements by time."),("05","Designed the interface","Semantic HTML, card-based dashboard, responsive CSS, dialogs and a compact mobile drawer."),("06","Connected persistence","Load from localStorage on startup and save profile and log after each action."),("07","Added tracking","Per-set checkboxes, optional load and notes; weekly calendar, adherence, activity minutes and recent history."),("08","Added data controls","Download a dated JSON backup and require confirmation before clearing personal entries."),("09","Reviewed privacy","Removed third-party font/script calls; escape user text; provide clear storage and safety explanations."),("10","Validated and published","Check JS syntax and static contract tests; smoke test the browser flows; publish GitHub source and Render static blueprint.")]
    steps_table=[["#","Action","What was implemented"]]+[[n,title,desc] for n,title,desc in steps]
    story += [table(steps_table,[35,112,357])]
    story += [P("Implementation choices","Sub"),table([["Technology","Role"],["HTML5 + CSS","Semantic structure, forms, dialogs, keyboard-operable controls, dashboard and phone layout."],["Vanilla JavaScript","Split generation, exercise selection, state changes, calendar math, local storage, JSON download."],["Browser APIs","localStorage for persistence; Blob/object URL for user-controlled export."],["Python unittest","Static project checks: profile inputs, local assets, accessibility/mobile hooks, and no unconfigured API calls."],["Node.js","`node --check app.js` validates syntax."],["GitHub Actions","Run syntax and project checks on pushes and pull requests."],["Render Static Site","Serves the public source files without a Python runtime or paid compute."],["LLM","No LLM is used at runtime. ChatGPT/Codex assisted development and writing; verify and personalize the work before representing it as your own."]],[128,376]),PageBreak()]

    # Data architecture & safety
    story += [P("04 · State, trust and safety","Section"),P("Stored record","Sub")]
    story += [table([["Key","Example fields"],["profile","goal, level, days, equipment, weekly target, session duration"],["sessions[]","template name, completion time, finished set count, optional load-derived volume, note"],["movement[]","activity label, whole minutes, timestamp"]],[110,394])]
    story += [Spacer(1,9),P("A change updates the in-memory object, writes one JSON value to localStorage, recomputes week totals, and renders the chosen screen. The downloadable export contains the full object and an export timestamp. The clear action asks first, then removes the local key and restores editable defaults.")]
    story += [P("Privacy and safety decisions","Sub")]
    story += bullets(["No backend API receives workout text, load entries or goals; no account or login is required.","No third-party runtime script, analytics SDK, model provider or vector store is configured.","Escape profile notes and activity labels before including them in HTML; cap note and activity lengths.","Workout suggestions are optional defaults; the UI doesn't claim to diagnose, prescribe rehabilitation or determine safe loads.","The activity-minutes reference is general U.S. adult public-health guidance. The app explicitly says it is optional, not a personal prescription.","Browser localStorage is convenient, not encrypted. Export before clearing browser data or moving devices."])
    story += [card([P("<b>Public-host note:</b> a static host still handles ordinary page requests and may see web-request metadata. TempoFit sends none of the workout form fields through an application request. Avoid entering details you do not want kept in your browser profile.","Callout")],PALE),P("The app links to CDC guidance for general context: adults are encouraged to accumulate at least 150 minutes of moderate aerobic activity weekly and do muscle-strengthening activity on at least two days. Activity can be broken into smaller periods; any movement is better than none. The app does not turn this into a requirement or a medical target.","Small"),PageBreak()]

    # Validation
    story += [P("05 · Testing and observed results","Section"),P("Automated checks are deliberately narrow: they test the code shape and safety contracts, not fitness outcomes. Browser smoke checks verify that the product flows work in a user interface.")]
    story += [table([["Check","What it covers","Observed result"],["Node syntax","`node --check app.js`","PASS"],["Python suite","Five static contract tests","5 / 5 PASS"],["HTML parser","Markup opens/closes without parser exception","PASS"],["Profile & plan","Change frequency, gear and duration; inspect movement substitutions","BROWSER CHECK"],["Workout log","Toggle set, input load, add note, finish; confirm history updates","BROWSER CHECK"],["Movement log","Record activity minutes and confirm weekly total","BROWSER CHECK"],["Export & delete","Download JSON, then confirm clear resets local data","BROWSER CHECK"],["Responsive layout","Check a narrow phone viewport and navigation","BROWSER CHECK"],["AI/privacy wording","No runtime LLM or user-data network request is claimed","PASS" ]],[108,244,152])]
    story += [Spacer(1,12),card([P("<b>Result interpretation:</b> passing syntax and project checks shows the deliverable is structurally consistent. It does not mean the routine has been clinically reviewed, tested in a user study, or proven to improve strength. Do not claim accuracy, training outcomes, or AI-agent capability from this MVP.","Callout")],PALE),P("Known limitations","Sub")]
    story += bullets(["The routine is a small curated template catalog, not a periodized program tuned by a coach.","Exercise substitutions are equipment-based; the app does not ask about injuries or physical limitations.","The load-volume estimate uses the low end of the rep range and is a rough record, not a strength assessment.","Local storage belongs to one browser profile and is not synchronized. The export is the backup/migration path.","No model evaluation, user study, or long-term fitness outcome is included."])
    story += [P("A strong engineering interview answer","Sub"),card([P("“I chose a local-first static architecture because this version's job is planning and recording—not cloud collaboration. I represented movements as metadata, generated split templates with deterministic filtering, derived progress from week-bounded logs, and included explicit data export/delete controls. The trade-off is that data stays on one device and the templates aren't a substitute for individual coaching. I intentionally didn't call it AI: a model would add cost and privacy risk without helping these transparent rules.”","Callout")],WHITE),PageBreak()]

    # Deploy / future
    story += [P("06 · Publish, explain and extend","Section"),P("Local preview","Sub"),P("From the TempoFit folder, run `python -m http.server 8000`, then open `http://localhost:8000`. No packages, API keys or environment variables are needed.")]
    story += [P("Publish checklist","Sub")]
    story += [table([["Step","Action"],["1","Create a public repository named `TempoFit` under `apatha12`."],["2","Upload the static site files, tests, `render.yaml`, README, license and this guide."],["3","Open Render → New → Blueprint and enter the public Git repository URL."],["4","Review the Blueprint. Confirm the one service is a Static Site on the free plan and `staticPublishPath` is the repo root."],["5","Deploy and wait for the build status to become Live. Open the `.onrender.com` site and test the dashboard."],["6","Keep the demo account-free. Do not add private workout data or API keys to repository files."]],[34,470])]
    story += [P("Ways to extend the CS work","Sub")]
    story += bullets(["Split generation into pure functions and add unit tests for day-count, equipment, date-boundary and rep-range cases.","Validate and version imports from JSON; design migrations when the stored schema changes.","Improve screen-reader chart access with a compact weekly data table and test keyboard-only flows.","Add opt-in session scheduling and a calendar export; preserve a no-account default.","Prototype a retrieval-grounded coaching assistant only with reviewed sources, explicit user consent, evaluation cases, abstention rules, and human approval. Don't diagnose or auto-change training loads."])
    story += [P("Source references","Sub"),P('CDC, <link href="https://www.cdc.gov/physical-activity-basics/guidelines/adults.html" color="#5c7548">Adult Activity: An Overview</link>, general adult guidance. CDC, <link href="https://www.cdc.gov/physical-activity-basics/adding-adults/what-counts.html" color="#5c7548">What Counts as Physical Activity for Adults</link>. Both links are also available in the app safety panel.','Small'),Spacer(1,10),P("Project files: `index.html`, `styles.css`, `app.js`, `tests/test_project.py`, `README.md`, and `render.yaml`. The source, guide, and app should be reviewed and personally extended before a portfolio interview.","Small")]

    doc.build(story)
    print(OUT)


if __name__=="__main__":
    build()
