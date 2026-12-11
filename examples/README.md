# Examples

Rendered example memos are published to GitHub Pages from **fictional** golden cases only:
`golden-1-semiconductor`, `golden-3-budget-quick` (quick mode, Persian), `golden-6-fragile` (Phase 4.5 FRAGILE).
Sources live in `tests/golden/<case>/`. Render locally:

```bash
python scripts/render_memo.py --input tests/golden/golden-6-fragile/memo.md --format html -o memo.html
```
