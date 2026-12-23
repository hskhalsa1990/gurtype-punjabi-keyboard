"""Gurmukhi data cleaning, keyboard layout, autocorrect and simulated taps."""
import sqlite3, unicodedata
from math import dist
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent
ROWS = ["ੳਅੲਸਹ", "ਕਖਗਘਙ", "ਚਛਜਝਞ", "ਟਠਡਢਣ", "ਤਥਦਧਨ", "ਪਫਬਭਮ", "ਯਰਲਵੜ"]   # painti order
MARKS = "ਾਿੀੁੂੇੈੋੌੰਂੱ਼੍"
POS = {c: (x, y) for y, row in enumerate(ROWS) for x, c in enumerate(row)}
ALPHABET = "".join(ROWS) + MARKS

def norm(s):
    return unicodedata.normalize("NFC", s.strip())

def load_words(name="words.txt", script=r"[\u0A00-\u0A7F]+"):
    """Clean the list: normalise, keep Gurmukhi only, drop duplicates. Weight follows list order."""
    raw = (ROOT / name).read_text(encoding="utf-8").split()
    words = pd.Series([norm(w) for w in raw])
    words = words[words.str.fullmatch(script)].drop_duplicates().reset_index(drop=True)
    return pd.DataFrame({"word": words, "freq": range(len(words), 0, -1), "length": words.str.len()})

def edits1(w):
    s = [(w[:i], w[i:]) for i in range(len(w) + 1)]
    out = {a + b[1:] for a, b in s if b}
    out |= {a + b[1] + b[0] + b[2:] for a, b in s if len(b) > 1}
    out |= {a + c + b[1:] for a, b in s if b for c in ALPHABET}
    out |= {a + c + b for a, b in s for c in ALPHABET}
    return out - {w}

def suggest(typed, freq, k=3):
    typed = norm(typed)
    if typed in freq:
        found = [w for w in freq if w.startswith(typed)]
    else:
        found = [w for w in edits1(typed) if w in freq] or [w for w in freq if w.startswith(typed)]
    return sorted(found, key=lambda w: -freq[w])[:k]

def simulate_taps(n, seed=0):
    """SYNTHETIC taps with noise and a downward thumb bias."""
    rng = np.random.default_rng(seed)
    keys = list(POS)
    y = rng.integers(0, len(keys), n)
    X = np.array([POS[keys[i]] for i in y], float)
    return X + [0, 0.2] + rng.normal(0, 0.3, (n, 2)), y

def to_sqlite(df, path=":memory:"):
    con = sqlite3.connect(path)
    df.to_sql("words", con, if_exists="replace", index=False)
    return con
