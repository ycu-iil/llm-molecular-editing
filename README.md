# llm-molecular-editing

Code, evaluation data, editing idea libraries, and prompts for molecular-editing experiments with general-purpose LLMs.


The workflow compares four conditions: Unguided editing, Property-informed editing, Search-assisted editing, and Variety-oriented editing.
It uses 60 literature-derived molecular pairs, evaluated as 80 cases across EGFR, TK, metabolic stability, and permeability.
See [data/README.md](data/README.md) for input definitions and caveats.

## Install

Run the following commands from the repository root using Python 3.11.
On macOS, if your shell uses an ASCII locale and the checkout path contains non-ASCII characters, run `export LC_ALL=en_US.UTF-8` before installing and running commands.

### Using uv

Use uv version 0.9.5 or later:

```bash
uv sync --locked
```

The lockfile fixes the dependency versions, including RDKit.

### Using venv and pip

Python's built-in `venv` and `pip` can also install the package without uv:

```bash
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -e .
```

On Windows PowerShell, activate the environment with `.venv\Scripts\Activate.ps1` instead of `source .venv/bin/activate`.

This installs the dependencies declared in `pyproject.toml`.
Pip does not read `uv.lock`, so dependency versions can differ from the locked environment.

Keep the environment activated.
In the commands below, omit `uv run --locked` and invoke the installed command directly, for example:

```bash
llm-molecular-editing-experiment prepare --model gpt56 --run-id run00
llm-molecular-editing-experiment verify --model gpt56 --run-id run00
python -m unittest discover -s tests -v
```

### Dependency versions

The following versions are pinned in `uv.lock` and match the locally verified environment using Python 3.11.0.
Use `uv sync --locked` to install the locked dependency versions.

| Library | Version |
| --- | --- |
| RDKit | 2026.3.5 |
| NumPy | 2.4.6 |
| pandas | 3.0.5 |
| Matplotlib | 3.11.2 |
| OpenAI SDK (`openai`) | 3.2.0 |
| Anthropic SDK (`anthropic`) | 1.0.0 |
| Google Gen AI SDK (`google-genai`) | 2.19.0 |
| PyYAML | 6.0.3 |

## Experiment settings

| `--model` | Provider model ID | Conditions |
| --- | --- | --- |
| `gpt56` | `gpt-5.6-luna` | All four conditions |
| `gpt52` | `gpt-5.2` | Variety-oriented editing |
| `gpt54` | `gpt-5.4` | Variety-oriented editing |
| `gpt55` | `gpt-5.5` | Variety-oriented editing |
| `gpt6` | `gpt-6-luna` | Variety-oriented editing |
| `gpt6sol` | `gpt-6-sol` | Variety-oriented editing |
| `gpt61sol` | `gpt-6.1-sol` | Variety-oriented editing |
| `gpt62sol` | `gpt-6.2-sol` | Variety-oriented editing |
| `claude` | `claude-sonnet-5` | Variety-oriented editing |
| `gemini` | `gemini-3.5-flash-lite` | Variety-oriented editing |
| `posthoc` | `gpt-5.6-luna` | Six assigned additional editing ideas |

These are the recorded model identifiers.
Availability for a new run depends on the provider and your account; a model ID is not a guarantee of an immutable backend.
The files in `configs/experiments/` define parameters, target-property text, input data, and prompt selection.
Initial output-token limits in these fresh-run configs are 16,384 for Claude and 8,192 for Gemini; effort and thinking level are both medium.
GPT-6 Sol, GPT-6.1 Sol, and GPT-6.2 Sol use medium reasoning effort.
The other GPT settings use provider defaults.

Three independent run IDs are used: `run00`, `run01`, `run02`.
General and property-specific editing ideas are supplied in separate calls.
Identical parent inputs are shared within a component and run, including matching EGFR/TK calls.
Independent editing idea/call slots remain distinct.
Search-assisted editing sharing also requires the same source-exclusion prompt.

New stochastic responses will differ from the paper's saved candidate pools.

## Prepare and verify inputs (offline)

Run commands from the repository root.
Preparing inputs requires no credentials and makes no API calls.
A full preparation writes provider-native request files, rendered prompts, scoring targets, and provenance under `runs/`.

```bash
uv run --locked llm-molecular-editing-experiment prepare --model gpt56 --run-id run00
uv run --locked llm-molecular-editing-experiment verify --model gpt56 --run-id run00
```

Repeat for `run01` and `run02`, and select other models from the table as needed.
Existing prepared files are not overwritten.
Each model/run plan records both independent API-request counts and scoring-request counts.
For example, the four GPT-5.6 conditions prepare 43,448 API requests for 54,160 scoring requests per run.

## Submit, check, and collect (provider API access)

Set the applicable credential environment variable in your shell: `OPENAI_API_KEY`, `ANTHROPIC_API_KEY`, or `GEMINI_API_KEY`.
Do not put credentials in configuration files.

The `submit` command sends paid generation requests.
Check the prepared request counts first.
`status` and `collect` access the provider API to retrieve batch states and responses.

```bash
uv run --locked llm-molecular-editing-experiment submit --model gpt56 --run-id run00
uv run --locked llm-molecular-editing-experiment status --model gpt56 --run-id run00
uv run --locked llm-molecular-editing-experiment collect --model gpt56 --run-id run00
```

The workflow verifies prepared inputs and their source-file hashes before submission.
A repeated `submit` skips batches with a saved submission record.
If the provider accepted a batch but saving its local submission record failed, check the provider's batch list before resubmitting.

Collection keeps candidate-free responses and errors instead of silently removing their generation opportunities.
Search-assisted editing responses are audited for exposure to the excluded evaluation source.

## Export and summarize (offline)

After collecting every batch in a run:

```bash
uv run --locked llm-molecular-editing-experiment export --model gpt56 --run-id run00
```

This writes `runs/gpt56/results/run00.csv.gz`.
Each shared response is expanded to its target evaluation cases, and exact matching is recalculated against each reference child.
Source batch/request identifiers remain in the table.
General and property-specific candidates are pooled into the main Variety-oriented editing condition; their request indices are kept distinct.
For Search-assisted editing, `raw_exact_match` preserves structural matching and `exact_match` / `eligible_exact_match` apply the source-exclusion audit.

After exporting all three runs:

```bash
uv run --locked llm-molecular-editing-summary \
  --results runs/gpt56/results/run00.csv.gz \
            runs/gpt56/results/run01.csv.gz \
            runs/gpt56/results/run02.csv.gz \
  --output-dir runs/gpt56/summary
```

This produces repeat-aware exact-match tables.
The full offline analysis below also calculates diversity, candidate validity, and candidates per request.

## Offline analysis

Analyze exported candidate tables without calling any model API:

```bash
uv run --locked llm-molecular-editing-analyze \
  --results runs/gpt56/results/run00.csv.gz \
            runs/gpt56/results/run01.csv.gz \
            runs/gpt56/results/run02.csv.gz \
  --output-dir runs/gpt56/analysis
```

The default evaluation set is `data/evaluation_sets/evaluation_set.csv`.
Use `--evaluation-set PATH` to specify another compatible set.
Input tables must retain the exported run, model, scoring-slot, and generation-request identifiers, including rows for requests returning no candidates.
The command checks molecular pairs, recomputes structural Exact Match, and rejects duplicate scoring rows and missing evaluation cases within the observed properties.
Three runs are required by default; `--expected-runs N` changes this check.

Outputs are CSV tables and PDF/PNG plots in `figures/`.
Use `--no-figures` for tables only.
The paper's adopted saved candidates are in [`results/`](results/README.md).
That guide provides commands for reanalyzing the saved prompt comparison, eight-model GPT comparison, cross-provider model comparison, and Posthoc condition.

For a model comparison, supply the exported tables for all models and select the same condition:

```bash
uv run --locked llm-molecular-editing-analyze \
  --results runs/gpt56/results/run*.csv.gz \
            runs/claude/results/run*.csv.gz \
            runs/gemini/results/run*.csv.gz \
  --prompts variety-oriented --group-by model \
  --output-dir runs/model_comparison
```

To analyze the exploratory Posthoc condition, add `--posthoc-results runs/posthoc/results/run00.csv.gz runs/posthoc/results/run01.csv.gz runs/posthoc/results/run02.csv.gz` to the single-model analysis command.
These files must contain only the additional exported requests, including EGFR-to-TK rescoring.
Analysis creates a separate `posthoc_variety_oriented` condition by combining them with the ordinary Variety-oriented editing pool.
It retains the original main conditions.
Posthoc uses adaptively assigned extra editing ideas and a different budget.

## Layout and validation

- `data/`: fixed evaluation set, source registry, editing idea libraries, and construction records.
- `configs/`: molecular-editing prompts, fresh-run model settings, and Posthoc assignments.
- `src/llm_molecular_editing/`: provider adapters, generation, collection, scoring, analysis, and plotting code.
- `tests/`: offline tests for the workflow, source audit, and structural matching.
- `results/`: saved paper candidates.
- `runs/`: locally generated inputs and results, excluded from Git.

To check the installation and run the offline tests without calling model APIs:

```bash
uv run --locked python -m unittest discover -s tests -v
```

## How to Cite

```bibtex
@article{}
```

## License

The source code and accompanying software documentation are distributed under the [MIT License](LICENSE).
Third-party dependencies and materials, model services, and model-generated outputs remain subject to any applicable licenses, terms, and third-party rights.
Model-generated edit descriptions and rationales may be inaccurate and should be checked against the molecular structures and primary sources.

## Contact

- Tatsuya Yoshizawa (w245515e@yokohama-cu.ac.jp)
- Kei Terayama (terayama@yokohama-cu.ac.jp)
