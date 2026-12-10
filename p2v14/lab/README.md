# Lab: classify synthetic log lines with an AI API

Sends eight synthetic log lines to the Claude API in one request, asks for structured output (a label and evidence per line), validates the answer, and handles errors and cost.

```bash
pip install anthropic
python3 classify_logs_api.py sample_logs.txt --dry-run         # print the request, send nothing
python3 classify_logs_api.py sample_logs.txt --mock            # local fake API: no key, no cost
python3 classify_logs_api.py sample_logs.txt --mock-error 429  # practice error handling
python3 classify_logs_api.py sample_logs.txt --mock-error 529; echo "exit=$?"
export ANTHROPIC_API_KEY=...                                    # only with approval; never commit it
python3 classify_logs_api.py sample_logs.txt
```

| File | What it is |
|---|---|
| `classify_logs_api.py` | the classifier: dry run, mock mode, structured output, validation, retries, token and cost report |
| `sample_logs.txt` | eight synthetic log lines: benign, suspicious and needs-review |

`--mock` is a local fake API built from simple rules, not a model; it runs the real SDK code path. The model defaults to the one set in the script; change it with `CLAUDE_MODEL`. `PRICE_IN_PER_MTOK` and `PRICE_OUT_PER_MTOK` are example rates: set them from the official pricing page before trusting the estimate.

The same script returns in P2-V18, where you evaluate it against a labeled set. The sample lines come from that set's `golden.tsv`, so you can check the labels you get. All data is synthetic, with documentation and private IP ranges.
