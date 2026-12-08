# Saved paper results

These are the adopted saved results for offline reanalysis.
Candidate strings, scoring observations, and failed or empty request slots are retained.
Older, rejected result pools and intermediate outputs are not included.

## Files

- `gpt56.csv.gz`: GPT-5.6 Luna, Unguided editing, Property-informed editing, and Variety-oriented editing.
- `gpt56-research.csv.gz`: GPT-5.6 Luna, Search-assisted editing.
- `{gpt52,gpt54,gpt55,gpt6luna,gpt6sol,gpt61sol,gpt62sol,claude,gemini}.csv.gz`: Variety-oriented editing model comparisons.
- `posthoc-additional.csv.gz`: only the additional Posthoc results, including EGFR-to-TK rescoring.
  The six evaluation pairs account for 18 generation requests across three runs and 27 scoring requests, with 45 candidate scoring rows.
  Combine these with the ordinary Variety-oriented editing pool when analyzing the exploratory Posthoc condition.

Candidate tables retain the model, run, property, evaluation case, editing idea, candidate rank and SMILES, molecular pair, status, structural Exact Match, source eligibility, and generation-request identity.
`edit_summary` and `editor_rationale` contain the saved model-generated edit description and rationale, copied verbatim.
Missing text stays empty.
These text fields do not affect structural scoring.
Token/latency records and provider batch metadata are omitted.
These are processed candidate tables, not raw API responses.

The canonical candidate files are compressed CSVs.
Uncompressed `.csv` copies created for inspection are excluded from Git to avoid distributing duplicates.

`source_request_id` is an opaque deterministic identifier.
The same generation request retains the same identifier wherever its candidates are rescored.
Distinct source request identities remain distinct.
The identifiers expose no original batch IDs or internal paths.
Scoring rows are not deduplicated, so shared pools still contribute observations to each applicable evaluation case.
Requests returning no candidates retain an empty candidate row and their status.

For these saved tables, `exact_match` is the raw structural match.
`eligible_exact_match` applies source exclusion in Search-assisted editing, and `candidate_source_valid` retains the saved eligibility decision.
Use the analysis command below: it checks these flags and uses eligible matches for recovery.
The simpler summary command without an audit input uses raw `exact_match`, so use `llm-molecular-editing-analyze` for these saved Search-assisted editing results.
Request-level audit records, search histories, and full response bodies are not included.
The stored eligibility decisions can be used for reaggregation but cannot be independently reconstructed from the published files alone.

Nonempty placeholders such as `N/A` remain invalid candidate observations.
Three `N/A` observations were treated as missing by the historical diversity CSV loader.
Retaining them changes auxiliary supplied-candidate counts; valid-candidate diversity, Exact Match, and the saved quality metrics are unchanged.

## Reanalyze

Run from the repository root after installing the package.
These commands read saved files and do not call a model API.

### Prompt comparison

```bash
uv run --locked llm-molecular-editing-analyze \
  --results results/gpt56.csv.gz \
            results/gpt56-research.csv.gz \
  --output-dir runs/paper/prompt-comparison
```

### Cross-provider model comparison

```bash
uv run --locked llm-molecular-editing-analyze \
  --results results/gpt56.csv.gz \
            results/claude.csv.gz \
            results/gemini.csv.gz \
  --prompts variety-oriented --group-by model \
  --output-dir runs/paper/model-comparison
```

### GPT version comparison

```bash
uv run --locked llm-molecular-editing-analyze \
  --results results/gpt52.csv.gz \
            results/gpt54.csv.gz \
            results/gpt55.csv.gz \
            results/gpt56.csv.gz \
            results/gpt6luna.csv.gz \
            results/gpt6sol.csv.gz \
            results/gpt61sol.csv.gz \
            results/gpt62sol.csv.gz \
  --prompts variety-oriented --group-by model \
  --output-dir runs/paper/gpt-version-comparison
```

### Posthoc

Add `--posthoc-results results/posthoc-additional.csv.gz` to the single-model prompt-comparison command.
The analysis keeps Posthoc as a separate exploratory condition with an adaptively assigned additional budget.
Use `--no-figures` for tables only.

Summary tables are generated from the candidate files by the analysis commands above.
Reaggregation of all distributed candidate pools, including Posthoc, agrees with the manuscript, SI, and supplementary-data metrics.
The auxiliary count differences for the three placeholders are described above.
The new-run model configs describe initial parameters; some saved pools incorporate historical retries with different output limits.
Full provider responses and the complete execution history are outside this minimal distribution.
