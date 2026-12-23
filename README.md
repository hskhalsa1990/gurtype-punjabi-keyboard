# GurType — ਪੰਜਾਬੀ ਕੀਬੋਰਡ

A small Gurmukhi web keyboard with autocorrect, plus a Python data science notebook.

![3D akhar usage](akhar_360.gif)

## ਫੀਚਰ
- ਗੁਰਮੁਖੀ ਕੀਬੋਰਡ, ਸ਼ਬਦ ਸੁਝਾਅ, ਨਵੇਂ ਸ਼ਬਦ ਸਿਖਾਉਣਾ
- ਲਿਖਿਆ ਸੁਣੋ (needs a Punjabi voice on the device), ਕਾਪੀ, ਡਾਰਕ ਮੋਡ
- ਰੋਮਨ ਤੋਂ ਗੁਰਮੁਖੀ ਟਾਈਪਿੰਗ, ਅਗਲੇ ਸ਼ਬਦ ਦਾ ਸੁਝਾਅ, ਟਾਈਪਿੰਗ ਅਭਿਆਸ, ਡਰਾਫਟ ਸੇਵ
- Data cleaning, pandas, SQLite, kNN, 3D 360° chart

- ਨੋਟ ਸੇਵ ਕਰੋ, ਲੱਭੋ ਅਤੇ ਬਦਲੋ, ਸਾਂਝਾ ਕਰੋ, .txt ਡਾਊਨਲੋਡ, ਅੱਖਰਾਂ ਦਾ ਆਕਾਰ, ਅਭਿਆਸ ਵਿੱਚ ਸ਼ਬਦ/ਮਿੰਟ

- ਸਪੈਲਿੰਗ ਜਾਂਚ, ਤਿਆਰ ਵਾਕ, ਨੋਟਾਂ ਦਾ ਬੈਕਅੱਪ

- ਕਰਸਰ ਵਾਲੀ ਥਾਂ 'ਤੇ ਟਾਈਪਿੰਗ, ⌫ ਦਬਾ ਕੇ ਰੱਖੋ, ਭਾਸ਼ਾ ਅਤੇ ਅਭਿਆਸ ਦਾ ਵਧੀਆ ਸਕੋਰ ਯਾਦ

- ਕਰਸਰ ਵਾਲੇ ਸ਼ਬਦ ਲਈ ਸੁਝਾਅ, ਆਪਣੀ .txt ਫ਼ਾਈਲ ਤੋਂ ਸ਼ਬਦ ਸਿਖਾਓ

- ਪੂਰਾ ਸ਼ਬਦ ਮਿਟਾਓ, ਕੰਬਣੀ, ਸਿੱਖੇ ਸ਼ਬਦ ਹਟਾਓ

- ਲਿਖਤ ਤੋਂ ਤਸਵੀਰ ਕਾਰਡ, ਵੱਡੇ ਬਟਨ

## English
The language button cycles ਪੰਜਾਬੀ → हिंदी → English. English has a QWERTY layout with Shift and a small starter word list (`words_en.txt`).

## हिंदी
The language button switches to a Devanagari layout with a small starter word list (`words_hi.txt`), Roman typing (`^` adds a halant) and next-word suggestions.

## ਹੋਰ
More writing styles, note formatting, drafting, two-way interpreter, photo text extraction and explanation, web search. Photo and web search work only when the page runs as a claude.ai artifact, not with `server.py`.

Undo and clear, Gurmukhi digits, punctuation, emoji, custom AI instructions.

## AI ਫੀਚਰ
Grammar fix, formal/casual rewrite, translation, summary, reply ideas and voice typing (browser support varies). To use the AI buttons locally:
```bash
export ANTHROPIC_API_KEY=your-key   # never commit this
python server.py                    # open http://localhost:8000
```
Your text is sent to the Claude API, and API use is billed to your key.

## Run
Open `standalone.html` in a browser. To rebuild:
```bash
pip install -r requirements.txt
python -m unittest discover 
npx -p typescript@5.6.3 tsc -p .
python build.py
jupyter lab GurType.ipynb
```

## Limitations
The word list in `words.txt` is a small hand-written starter, ordered by rough judgement, not measured frequency. Taps are synthetic. This is a web keyboard, not an Android input method.

## CI
To enable GitHub Actions, create `.github/workflows/ci.yml` and paste the contents of `ci.yml`.

## License
MIT
