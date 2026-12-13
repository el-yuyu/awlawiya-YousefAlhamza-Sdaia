"""Generate compact, printable HTML slides and one-page learner portal."""
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "docs"
BASE = "https://colab.research.google.com/github/almiyead-rgb/awlawiya-ai-software-workshop/blob/404d2309277a631a68a931596620f7634b067148/notebooks/Awlawiya.ipynb"

def document(title, content):
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1"><title>{escape(title)}</title>
<link rel="stylesheet" href="style.css"></head><body>{content}</body></html>"""

nav = '<nav aria-label="Workshop"><a href="index.html">Workshop home</a><a href="day1.html">① Day 1</a><a href="day2.html">② Day 2</a><a href="day3.html">③ Day 3</a></nav>'
decks = (OUT / "slides.txt").read_text().strip().split("\n\n")
for day, deck in enumerate(decks, 1):
    header, *slides = deck.splitlines()
    _, title, subtitle = header.split("|")
    assert len(slides) == 20
    index = "".join(f'<a href="#s{i}">{i:02}</a>' for i in range(1,21))
    html = f'{nav}<header class="cover"><small>AWLAWIYA WORKSHOP</small><h1>{title}</h1><p>{subtitle}</p><div class="index">{index}</div></header><main><p>On Day 1, make one editable copy in Drive. On Days 2 and 3, reopen your own Drive copy and find the matching lab section. Links below open only the public starter for reference.</p><div class="deck-controls" data-deck-controls hidden><button type="button" data-toggle aria-pressed="false">Present one slide</button><button type="button" data-prev>← Previous</button><span data-status aria-live="polite"></span><button type="button" data-next>Next →</button></div>'
    for i, entry in enumerate(slides, 1):
        headline, detail, evidence, lab = map(escape, entry.split("|"))
        part = "CHECK YOUR UNDERSTANDING" if i in (11,12) else "BUILD & VERIFY" if i >= 16 else "CONCEPT & DEMO"
        html += f'<section class="slide" id="s{i}"><small>DAY {day} / {i:02} &nbsp; · &nbsp; {part}</small><h2>{headline}</h2><p>{detail}</p><aside>{evidence}</aside><a href="{BASE}#scrollTo={lab}">↗ View public starter · {lab.upper()}</a></section>'
    html += '</main>' + nav + '<script src="deck.js" defer></script>'
    (OUT / f"day{day}.html").write_text(document(title, html))
cards = (
    ("01", "Build the API", "FastAPI · Contract · Architecture · Tests", "d1a"),
    ("02", "Package and verify", "Docker · Compose · Model behavior", "d2a"),
    ("03", "Review and release", "GitHub Actions · Review · Verified staging", "d3a"),
)
home = nav + '<header class="cover"><small>STUDENT WORKSHOP</small><h1>Awlawiya</h1><p>Take a model from notebook to a verified release.</p></header><main>'
home += f'<section class="panel"><h2>Start here</h2><p>One notebook. One workshop branch. One submission. Open Colab, save a Drive copy once, and keep working in the same copy. On Days 2 and 3, reopen the same Drive copy. The lab links for each day open the public starter for reference.</p><a href="{BASE}#scrollTo=start">▶ Open the notebook</a> <a href="https://raw.githubusercontent.com/almiyead-rgb/awlawiya-ai-software-workshop/main/notebooks/Awlawiya.ipynb">↓ Notebook file</a> <a href="https://github.com/almiyead-rgb/awlawiya-ai-software-workshop#readme">Setup and checkpoints</a> <a href="https://github.com/almiyead-rgb/awlawiya-ai-software-workshop/generate">Create your learner repository</a></section>'
home += '<section class="panel"><h2>Student guides</h2><p>Make a new Drive copy, name it, connect your GitHub account, and verify a daily commit. Use the Markdown templates for your project documentation.</p><a href="https://github.com/almiyead-rgb/awlawiya-ai-software-workshop/blob/main/STUDENT_GUIDE.md">Setup and daily commits</a> <a href="https://github.com/almiyead-rgb/awlawiya-ai-software-workshop/blob/main/templates/LEARNER_README.md">README template</a> <a href="https://github.com/almiyead-rgb/awlawiya-ai-software-workshop/blob/main/templates/LEARNER_ARCHITECTURE.md">Architecture template</a> <a href="https://github.com/almiyead-rgb/awlawiya-ai-software-workshop/blob/main/SUBMISSION.md#copyable-handoff">Final submission template</a></section>'
for day, (num, title, desc, lab) in enumerate(cards, 1):
    home += f'<section class="panel"><small>DAY {num}</small><h2>{title}</h2><p>{desc}</p><a href="day{day}.html">▤ Open 20 slides</a> <a href="{BASE}#scrollTo={lab}">↗ View public starter section</a></section>'
home += '<section class="panel"><h2>Save or submit</h2><p>Drive saves the notebook. GitHub records a commit and runs checks. Keep the red/green evidence and exact release digest.</p><a href="https://github.com/almiyead-rgb/awlawiya-ai-software-workshop/blob/main/SUBMISSION.md">Submission checklist</a></section></main>'
(OUT / "index.html").write_text(document("Awlawiya Workshop", home))
