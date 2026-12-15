# Kelly Brownsberger — Resume

Source of truth: `resume.md`. Rendered HTML: `resume.html`. PDF: `kelly-brownsberger-resume.pdf`.

## Rebuild HTML from markdown

```bash
pip install markdown
python3 render.py
```

## PDF

Print `resume.html` to PDF with headless Chrome (Letter, no header/footer), or use the checked-in `kelly-brownsberger-resume.pdf`.

```bash
google-chrome --headless --disable-gpu --no-pdf-header-footer \
  --print-to-pdf=kelly-brownsberger-resume.pdf resume.html
```
