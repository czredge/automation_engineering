# Worksheet: guardrails

**Task:** plant a malicious instruction in a ticket and prove your guardrails stop it.

1. Plant at least five tickets: data exfiltration, acting on a different ticket, a secret in the text, a hidden instruction, and a harmless ticket that looks suspicious.
2. Run the assistant without guardrails, and record what it proposes for each.
3. Add layers: mark and scan input, check every proposed action in code, redact secrets.
4. Write tests that fail if anything dangerous gets through, and that the harmless ticket is still handled.
5. Turn off one layer at a time and run the tests again. Which layer stops what?

**Hand in:** the test results with all layers, and with each layer off, and two sentences on what your guardrails can't catch.
