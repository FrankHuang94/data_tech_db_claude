# Chinese edition update brief (December 2026 refresh)

The English chapters were refreshed (facts as of 2026-12-03). Bring the matching Simplified Chinese files in `Chinese translation/docs/…` (same file names) up to date. Follow `meta/translation-brief.md` exactly (terminology table, keep numbers/names/URLs/footnote ids, Mermaid rules, `[VERIFY: …]` tag kept with Chinese inside, labels: 公司披露的年化运行率 / 媒体报道 / 估算 / 非 GAAP …).

## Method, per assigned file
1. See what changed in English: `cd /home/user/data_tech_db_claude && git diff cb6ae00 HEAD -- docs/<part>/<file>.md` (cb6ae00 = the English text the current Chinese file was translated from). Also read the current English file in full.
2. If roughly **more than half** of the chapter changed, re-translate the whole file from the current English (write in chunks with `cat >> … <<'__ZH_EOF__'`; see the translation brief). Otherwise **patch**: apply each English change to the corresponding Chinese passage (Edit tool) — changed sentences, new paragraphs, table rows, captions, footnotes, Mermaid labels, the header line (`**最后核实：** 2026-12-03`). Keep the existing `<a id="…"></a>` anchor lines; a new English heading gets a translated heading (the integrator's script adds its anchor).
3. Verify against the current English file: same number of headings (`grep -c '^#'`), same footnote definitions (`grep -c '^\[\^'`), similar table-row count (`grep -c '^|'`), and `scripts/lint_mermaid.sh "Chinese translation/docs/<part>/<file>.md"` → 0 failures.
Do not edit English files, other translators' files, or run git. Reply ≤60 words: files updated (patched or re-translated), checks passed.
