# tools

The two scripts as they were used in the workshop, kept for the record.

- `build_checked.py` builds each chapter's `CHECKED.md` from its fact-check
  files.
- `compare_sheets.py` reads the grade word at the head of each driver-sheet
  cell and writes `compare/grades.md` and `compare/grades.json`.

Both expect the workshop's layout, where a chapter folder holds
`chapter-vN.md` and its papers side by side. In this copy those files are
under each chapter's `working/` folder, so the scripts will not run here
unchanged.
