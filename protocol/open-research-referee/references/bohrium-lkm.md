# Optional Bohrium LKM access

Use an available Bohrium connector, or the bundled `scripts/bohrium_lkm.py`
adapter when Python 3.10+ and `BOHR_ACCESS_KEY` are configured. The adapter uses
the Python standard library. If access is unavailable or a request fails,
continue with supplied references and permitted web search, noting any material
literature limits.

Run these commands from the skill directory, replacing the query text with the
actual contribution under review:

```text
python scripts/bohrium_lkm.py papers --query "result and method under review" --keyword "relevant method" --out papers.json
python scripts/bohrium_lkm.py search --query "specific conclusion under review" --scope conclusion --out claims.json
python scripts/bohrium_lkm.py reasoning --query "specific argument under review" --out reasoning.json
```

For a requested literature cutoff or date range, add `--from-date YYYY-MM-DD`
or `--to-date YYYY-MM-DD` as appropriate. When no range is supplied, leave the
date filters unset and record the comparison date with the query. For decisive
comparisons, check the dates and versions against the original sources, and
treat a preprint and its published article as versions of the same work.

Use a new output filename for each request. The output records the query,
response and success or error without recording the access key. `--dry-run`
prepares a request without retrieval.

For a known paper, `graph --doi DOI --out graph.json` or
`references --doi DOI --out references.json` can locate related claims and papers.
Use identifiers actually returned by the service; paper and LKM identifiers are
not interchangeable, so use DOI to connect records. An unavailable graph does
not imply the paper has no relevant results. LKM summaries are discovery aids;
check the original argument before relying on a comparison.

For additional options, use the operation's `--help`. Official interface details:
[Bohrium LKM documentation](https://github.com/dptech-corp/bohrium-skills/blob/main/zh/bohrium-lkm/SKILL.md).
