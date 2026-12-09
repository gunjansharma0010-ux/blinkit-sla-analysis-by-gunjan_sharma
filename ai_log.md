# AI-assisted workflow log

## Prompt
**Task:** Draft a concise operations-review report from the verified metrics below.
**Context:** Simulated Blinkit delivery SLA dataset, 5 Oct–1 Nov 2026. Verified values: overall 79.01%; first seven days 80.97%; last seven days 76.14%; weakest cells Whitefield-Lunch 42.63%, Andheri-Evening 48.49%, Koramangala-Evening 59.54%; Fruits & Vegetables 62.40%; target 80%.
**Constraints:** Use only supplied numbers; do not recompute; do not invent causes; state comparison benchmarks; note simulated data and daily noise.
**Format:** Headline, audience/timeline, source/period, decision, findings, evidence, recommendations, next steps, limitations; under 350 words.

## First-draft issues and fixes
- Issue: AI attributed delays to traffic without evidence. Fix: added “do not invent causes; write cause unknown where evidence is absent.”
- Issue: AI said performance “collapsed” without a benchmark. Fix: required every comparison to name its benchmark and removed hype language.

## Validation note
- **Title:** Blinkit Delivery SLA Diagnostic
- **Sources:** `kpi_summary.csv`, `cluster_band_cells.csv`, `category_compliance.csv`, `daily_compliance.csv`, `focus_delivery_minutes.csv`.
- **AI usage:** Drafted report wording only from verified values.
- **Manual checks:** Re-ran SQL exports; checked KPI, cell ranks, category values and row counts.
- **Changes made:** Removed unsupported causal claims; added explicit comparisons and limitations.
- **Analysis limits:** Simulated data; no rider, traffic, inventory or weather attributes; cannot establish causes.
