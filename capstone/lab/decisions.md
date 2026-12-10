# Decision record: how the access assistant works

## 1. Who makes the change?
- **Option A, an AI agent with directory admin rights** (what was asked for): fastest to build. Rejected: a wrong or manipulated answer becomes a wrong change, instantly, with no limit. Security won't accept it.
- **Option B, the assistant proposes, a person approves, a narrow account acts** (chosen): the model can only *suggest*; the approval service holds an account that can add people to four groups and nothing else.
- **Option C, a request form, no AI**: cheapest and most predictable. Not chosen *yet*: people keep writing free text in tickets and email. Revisit if the evaluation can't reach its target.

## 2. Code-driven steps, or an agent loop?
The steps are always the same (read, extract, check, propose), so code runs them. The model does one thing: turn free text into {user, group, reason}.

## 3. Who approves?
The group's owner, in chat, with the evidence. Not IT: IT can't judge who should see finance reports.

## 4. Which model?
The lab uses a small scripted stand-in. Before go-live, run `evaluate.py` against the real model (Ollama, llama.cpp's llama-server or LM Studio) and keep the targets.

**Consequences:** two extra moving parts (MCP server, approval service); access still depends on a person answering, so chat reminders matter; the it and managers groups stay manual.
