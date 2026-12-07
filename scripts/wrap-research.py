# Wraps the marked output in a plain page. Called by build-research.sh.
import re
PAGES = [
    ("evidence-summary", "index.html", "Research summary"),
    ("post-log", "post-log.html", "Post log"),
]
TEMPLATE = """<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · Traffic violation reports concept</title>
<style>
  :root {{ color-scheme: light; }}
  body {{ margin: 0; background: #fff; color: #111; font: 16px/1.6 -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; }}
  main {{ max-width: 760px; margin: 0 auto; padding: 32px 20px 80px; }}
  nav {{ font-size: 14px; margin-bottom: 24px; }}
  h1 {{ font-size: 28px; line-height: 1.2; letter-spacing: -0.01em; }}
  h2 {{ font-size: 20px; margin-top: 40px; border-top: 1px solid #ddd; padding-top: 20px; }}
  h3 {{ font-size: 17px; margin-top: 28px; }}
  a {{ color: #111; }}
  code {{ font: 0.9em ui-monospace, Menlo, monospace; background: #f2f2f2; padding: 1px 4px; border-radius: 3px; }}
  .table-wrap {{ overflow-x: auto; }}
  table {{ border-collapse: collapse; font-size: 14px; margin: 16px 0; min-width: 600px; }}
  th, td {{ border: 1px solid #ddd; padding: 6px 8px; text-align: left; vertical-align: top; }}
  th {{ background: #f2f2f2; }}
  blockquote {{ margin: 0; padding-left: 14px; border-left: 3px solid #111; }}
</style>
</head>
<body>
<main>
<nav><a href="../">Overview</a> · <a href="../deck.pdf">Deck (PDF)</a> · <a href="../wireframe/">Wireframe</a> · <a href="./">Research summary</a> · <a href="post-log.html">Post log</a></nav>
{body}
</main>
</body>
</html>
"""
for src, out, title in PAGES:
    body = open(f"/tmp/{src}.body.html").read()
    body = body.replace("<code>post-log.md</code>", '<a href="post-log.html">the post log</a>')
    body = re.sub(r"<table>", '<div class="table-wrap"><table>', body)
    body = body.replace("</table>", "</table></div>")
    open(f"research/{out}", "w").write(TEMPLATE.format(title=title, body=body))
    print("wrote", out)
