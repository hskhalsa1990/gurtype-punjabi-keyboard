"""Build web/data.js, the notebook (executing its cells) and web/standalone.html."""
import base64, contextlib, io, json, os
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

os.chdir(Path(__file__).resolve().parent)
from core import load_words, ROWS, MARKS

CELLS = [("markdown", "# GurType: ਪੰਜਾਬੀ ਕੀਬੋਰਡ ਡਾਟਾ ਸਾਇੰਸ\nTaps below are **synthetic**."),
("code", """from core import *
import matplotlib.pyplot as plt
df = load_words(); print(len(df), "clean words"); print(df.head().to_string(index=False))"""),
("markdown", "## SQL (SQLite)"),
("code", """con = to_sqlite(df)
print(pd.read_sql("SELECT length, COUNT(*) words FROM words GROUP BY length ORDER BY length", con).to_string(index=False))"""),
("markdown", "## Autocorrect"),
("code", """freq = dict(zip(df.word, df.freq))
for t in ["ਪੰਜਬੀ", "ਧੰਨਵਦ", "ਕਿਤਬ"]: print(t, "->", suggest(t, freq))"""),
("markdown", "## Machine learning: which key was tapped?"),
("code", """from sklearn.neighbors import KNeighborsClassifier
Xtr, ytr = simulate_taps(20000, 0); Xte, yte = simulate_taps(5000, 1)
keys = np.array(list(POS.values()))
base = ((Xte[:,None]-keys)**2).sum(-1).argmin(1)
print(f"nearest key: {(base==yte).mean():.1%}")
print(f"kNN:         {KNeighborsClassifier(25).fit(Xtr,ytr).score(Xte,yte):.1%}")"""),
("markdown", "## 3D chart, 360°"),
("code", """from matplotlib.animation import FuncAnimation, PillowWriter
use = {c: sum(w.count(c)*f for w, f in zip(df.word, df.freq)) for c in POS}
fig = plt.figure(figsize=(6,5)); ax = fig.add_subplot(projection="3d")
for c, (x, y) in POS.items():
    ax.bar3d(x, y, 0, .8, .8, use[c], color=plt.cm.viridis(use[c]/max(use.values())))
ax.set_title("Akhar usage on the painti grid"); ax.set_xlabel("column"); ax.set_ylabel("row")
FuncAnimation(fig, lambda i: ax.view_init(30, i*10), frames=36).save("akhar_360.gif", writer=PillowWriter(fps=10), dpi=70)""")]

ns, cells = {}, []
for i, (kind, src) in enumerate(CELLS):
    cell = {"cell_type": kind, "id": f"c{i}", "metadata": {}, "source": src.splitlines(True)}
    if kind == "code":
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            exec(src, ns)
        outs = [{"output_type": "stream", "name": "stdout", "text": buf.getvalue()}] if buf.getvalue() else []
        print(buf.getvalue(), end="")
        for n in plt.get_fignums():
            png = io.BytesIO()
            plt.figure(n).savefig(png, format="png", dpi=70)
            outs.append({"output_type": "display_data", "metadata": {}, "data": {"image/png": base64.b64encode(png.getvalue()).decode()}})
        plt.close("all")
        cell.update(execution_count=i, outputs=outs)
    cells.append(cell)
Path("GurType.ipynb").write_text(json.dumps({"cells": cells, "nbformat": 4, "nbformat_minor": 5,
    "metadata": {"kernelspec": {"name": "python3", "display_name": "Python 3"}}}, ensure_ascii=False), encoding="utf-8")

df = load_words()
data = {"words": dict(zip(df.word, map(int, df.freq))), "rows": ROWS, "marks": MARKS}
web = Path(".")
hi = load_words("words_hi.txt", r"[\u0900-\u0963\u0971-\u097F]+")
data["hi"] = {"words": dict(zip(hi.word, map(int, hi.freq))),
    "rows": ["अआइईउ", "ऊऋएऐओऔ", "कखगघङ", "चछजझञ", "टठडढण", "तथदधन", "पफबभम", "यरलवश", "षसहड़ढ़"], "marks": "ािीुूृेैोौंःँ्"}
en = load_words("words_en.txt", r"[a-z]+")
data["en"] = {"words": dict(zip(en.word, map(int, en.freq))), "rows": ["qwertyuiop", "asdfghjkl", "zxcvbnm"], "marks": ""}
(web / "data.js").write_text("const DATA=" + json.dumps(data, ensure_ascii=False) + ";", encoding="utf-8")
if (web / "app.js").exists():
    html = (web / "index.html").read_text(encoding="utf-8")
    html = html.replace('<link rel="stylesheet" href="style.css">', f"<style>{(web / 'style.css').read_text()}</style>")
    for n in ("data.js", "app.js"):
        html = html.replace(f'<script src="{n}"></script>', f"<script>{(web / n).read_text(encoding='utf-8')}</script>")
    (web / "standalone.html").write_text(html, encoding="utf-8")
