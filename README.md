# python_play

A sandbox repository for Python learning and experimentation.

## Contents

- **Python Mastery Roadmap** — A structured 12-stage curriculum from beginner to master-level Python developer, generated as both PDF and Word documents.
  - `roadmap_data.py` — curriculum data
  - `generate_roadmap.py` — generator script (regenerates the PDF/DOCX)
  - `Python_Mastery_Roadmap.pdf` — formatted PDF
  - `Python_Mastery_Roadmap.docx` — editable Word version

## Regenerate the roadmap

```bash
pip install reportlab python-docx
python generate_roadmap.py
```
