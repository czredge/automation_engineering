<p align="center"><a href="https://payhip.com/b/OuZG2"><img src="assets/cover.jpg" alt="Automation Engineering: the companion book to the video course" width="360"></a></p>

# Automation Engineering: lab files

Lab files for the **Automation Engineering** course and its companion book: one folder per lesson, with the scripts, sample data, configuration files, and worksheets for that lesson's lab.

**Videos and book:** each lesson's video is linked from its chapter in the *Automation Engineering* companion book. [Get the book](https://payhip.com/b/OuZG2).

## Get the files

Inside your practice lab VM (lesson P1-V4 shows you how to build it):

```
sudo apt install -y git
mkdir -p ~/labs && cd ~/labs
git clone https://github.com/czredge/automation_engineering.git
ls automation_engineering   # p1v1  p1v2  ...  capstone  dv1  ...  dv7
```

Without Git, choose **Code**, then **Download ZIP**, and unzip it into `~/labs/automation_engineering`. Before you start a new stage, run `git pull` in `~/labs/automation_engineering` to get updates. If you've changed files and `git pull` complains, keep your work on a branch of your own (`git switch -c my-work`) first.

## How it's organized

Each lesson has its own folder, named after the lesson: `p4v1` is Stage 4, lesson 1; `dv1` is the Data Engineering Essentials module, lesson 1. Start with the folder's `README.md`: it has the lab's goal, files, steps, a "You're done when" checklist, and fixes for common problems. Many folders also have a `WORKSHEET.md` with space for your evidence. If a step in the book and a folder's README differ, the README wins: it's updated when tools change.

P1-V4 sets up the practice lab in `~/practice-lab`: the help desk and chat (Docker Compose), and `directory.sh`, which starts the lab directory that Stage 3 on uses.

## Lessons

### Stage 1: Systems Foundations

| Folder | Lesson |
| --- | --- |
| [`p1v1`](p1v1/) | P1-V1 · How Computers Work |
| [`p1v2`](p1v2/) | P1-V2 · What Happens When You Run a Program |
| [`p1v3`](p1v3/) | P1-V3 · Files, Processes, and Services Explained |
| [`p1v4`](p1v4/) | P1-V4 · Build Your Practice Lab |
| [`p1v5`](p1v5/) | P1-V5 · Storage and Recovery |
| [`p1v6`](p1v6/) | P1-V6 · Addresses, Ports, and DNS |
| [`p1v7`](p1v7/) | P1-V7 · Troubleshooting a Failed Connection |
| [`p1v8`](p1v8/) | P1-V8 · Identity Fundamentals |
| [`p1v9`](p1v9/) | P1-V9 · Applications and Databases |
| [`p1v10`](p1v10/) | P1-V10 · Cloud Fundamentals |
| [`p1v11`](p1v11/) | P1-V11 · AI as a Learning Assistant |
| [`p1v12`](p1v12/) | P1-V12 · Stage 1 Project: Build, Break, Restore |

### Stage 2: Automation and AI

| Folder | Lesson |
| --- | --- |
| [`p2v1`](p2v1/) | P2-V1 · Command-Line Scripting |
| [`p2v2`](p2v2/) | P2-V2 · Python Fundamentals |
| [`p2v3`](p2v3/) | P2-V3 · Git and Collaboration |
| [`p2v4`](p2v4/) | P2-V4 · Containers |
| [`p2v5`](p2v5/) | P2-V5 · CI/CD |
| [`p2v6`](p2v6/) | P2-V6 · Configuration Management |
| [`p2v7`](p2v7/) | P2-V7 · Infrastructure as Code |
| [`p2v8`](p2v8/) | P2-V8 · Technical Communication |
| [`p2v9`](p2v9/) | P2-V9 · How AI Works |
| [`p2v10`](p2v10/) | P2-V10 · Understanding LLMs |
| [`p2v11`](p2v11/) | P2-V11 · Writing Useful Prompts |
| [`p2v12`](p2v12/) | P2-V12 · Verifying AI Outputs |
| [`p2v13`](p2v13/) | P2-V13 · AI for IT Work |
| [`p2v14`](p2v14/) | P2-V14 · AI APIs |
| [`p2v15`](p2v15/) | P2-V15 · Connecting AI to Information |
| [`p2v16`](p2v16/) | P2-V16 · Workflows and Agents |
| [`p2v17`](p2v17/) | P2-V17 · Securing AI Use |
| [`p2v18`](p2v18/) | P2-V18 · Evaluating AI Results |
| [`p2v19`](p2v19/) | P2-V19 · Stage 2 Projects |

### Stage 3: Automation Foundations

| Folder | Lesson |
| --- | --- |
| [`p3v1`](p3v1/) | P3-V1 · What to Automate and What Not To |
| [`p3v2`](p3v2/) | P3-V2 · PowerShell for Automation |
| [`p3v3`](p3v3/) | P3-V3 · Python Automation Patterns |
| [`p3v4`](p3v4/) | P3-V4 · Automating Files, Spreadsheets and Email |
| [`p3v5`](p3v5/) | P3-V5 · Schedules and Triggers |
| [`p3v6`](p3v6/) | P3-V6 · Errors, Retries and Idempotency |
| [`p3v7`](p3v7/) | P3-V7 · Secrets and Credentials for Automation |
| [`p3v8`](p3v8/) | P3-V8 · Stage 3 Project: Automate New-Hire Onboarding |

### Stage 4: APIs and Integration

| Folder | Lesson |
| --- | --- |
| [`p4v1`](p4v1/) | P4-V1 · How Web APIs Work |
| [`p4v2`](p4v2/) | P4-V2 · API Authentication and OAuth 2.0 |
| [`p4v3`](p4v3/) | P4-V3 · Working with JSON and Schemas |
| [`p4v4`](p4v4/) | P4-V4 · Pagination, Rate Limits and Reliability |
| [`p4v5`](p4v5/) | P4-V5 · Webhooks and Events |
| [`p4v6`](p4v6/) | P4-V6 · Building Your Own API with FastAPI |
| [`p4v7`](p4v7/) | P4-V7 · Integration Patterns |
| [`p4v8`](p4v8/) | P4-V8 · Testing Integrations |
| [`p4v9`](p4v9/) | P4-V9 · Stage 4 Project: Connect Ticketing to Chat |

### Stage 5: Workflow Automation Platforms

| Folder | Lesson |
| --- | --- |
| [`p5v1`](p5v1/) | P5-V1 · Workflow Engines and Low-Code Tools |
| [`p5v2`](p5v2/) | P5-V2 · Building a Multi-Step Workflow |
| [`p5v3`](p5v3/) | P5-V3 · Data Mapping and Transformation |
| [`p5v4`](p5v4/) | P5-V4 · Error Workflows and Alerting |
| [`p5v5`](p5v5/) | P5-V5 · Queues and Message Brokers |
| [`p5v6`](p5v6/) | P5-V6 · Event-Driven Automation |
| [`p5v7`](p5v7/) | P5-V7 · Code or Low-Code? |
| [`p5v8`](p5v8/) | P5-V8 · Stage 5 Project: Automate an IT Request Process |

### Stage 6: Operating Automation Safely

| Folder | Lesson |
| --- | --- |
| [`p6v1`](p6v1/) | P6-V1 · Service Accounts and Least Privilege |
| [`p6v2`](p6v2/) | P6-V2 · Token and Scope Hygiene |
| [`p6v3`](p6v3/) | P6-V3 · Audit Logs for Automations |
| [`p6v4`](p6v4/) | P6-V4 · Deploying Automations in Containers |
| [`p6v5`](p6v5/) | P6-V5 · Monitoring Automations |
| [`p6v6`](p6v6/) | P6-V6 · Change Management and Rollback |
| [`p6v7`](p6v7/) | P6-V7 · Stage 6 Project: Production-Ready Automation |

### Stage 7: AI Integration

| Folder | Lesson |
| --- | --- |
| [`p7v1`](p7v1/) | P7-V1 · Structured Output from AI Models |
| [`p7v2`](p7v2/) | P7-V2 · Tool Calling |
| [`p7v3`](p7v3/) | P7-V3 · Connecting AI with the Model Context Protocol |
| [`p7v4`](p7v4/) | P7-V4 · Retrieval for Business Knowledge |
| [`p7v5`](p7v5/) | P7-V5 · Agents: Planning, Tools and Limits |
| [`p7v6`](p7v6/) | P7-V6 · Human-in-the-Loop Approvals |
| [`p7v7`](p7v7/) | P7-V7 · Guardrails: Prompt Injection and Data Leaks |
| [`p7v8`](p7v8/) | P7-V8 · Evaluating AI Workflows |
| [`p7v9`](p7v9/) | P7-V9 · Cost, Speed and Reliability |
| [`p7v10`](p7v10/) | P7-V10 · Stage 7 Project: AI Ticket Triage Assistant |

### Stage 8: Delivering Automation to the Business

| Folder | Lesson |
| --- | --- |
| [`p8v1`](p8v1/) | P8-V1 · Discovery: Finding the Real Problem |
| [`p8v2`](p8v2/) | P8-V2 · Scoping and Success Measures |
| [`p8v3`](p8v3/) | P8-V3 · From Proof of Concept to Production |
| [`p8v4`](p8v4/) | P8-V4 · Documentation and Handover |
| [`p8v5`](p8v5/) | P8-V5 · Training Users and Driving Adoption |
| [`p8v6`](p8v6/) | P8-V6 · Measuring and Communicating Value |
| [`p8v7`](p8v7/) | P8-V7 · Stage 8 Project: Deliver for a Client |

### Professional Capstone

| Folder | Lesson |
| --- | --- |
| [`capstone`](capstone/) | Capstone · Capstone: Deliver an AI-Powered Automation |

### Module: Data Engineering Essentials

| Folder | Lesson |
| --- | --- |
| [`dv1`](dv1/) | D-V1 · How Data Systems Fit Together |
| [`dv2`](dv2/) | D-V2 · SQL for Engineers |
| [`dv3`](dv3/) | D-V3 · Building a Data Pipeline: Extract, Load, Transform |
| [`dv4`](dv4/) | D-V4 · Storage and File Formats |
| [`dv5`](dv5/) | D-V5 · Data Quality and Contracts |
| [`dv6`](dv6/) | D-V6 · Running Pipelines in Production |
| [`dv7`](dv7/) | D-V7 · Module Project: Source to Report |

## Safety

Everything here uses fictional companies, people and data, in a private practice lab with its own help desk, directory, chat, mail and approval services. The AI lessons use a small scripted stand-in model in the lab, with notes on running a real one. Some files are deliberately broken or contain fake secrets for the security lessons. Run the exercises only in your own lab, and never point an automation at systems or accounts you don't own or have written permission to change.

## Versions and your environment

Built and tested in 2026 with Ubuntu 24.04 LTS, Python 3.12 and 3.13, PowerShell 7.6, systemd 255, Docker 29, n8n 2 (self-hosted community edition), RabbitMQ 4, FastAPI, Playwright, the MCP Python SDK, PostgreSQL 18, DuckDB and Mailpit, plus the releases of other tools that were current at the time. Tools change: if you are reading this later, use the current versions and adjust commands, node names and APIs to match. The concepts carry forward even when the screens change.

**These scripts are examples, not finished tools.** They show one way to practice each skill. Making sure they work in your environment is your responsibility: read each script before you run it, adapt it to your setup, and run it only in your practice lab. They are provided as is, without warranty.

**No secrets here.** Lab files use placeholders. Generate your own passwords and tokens in your lab, and never commit them.

## License

Copyright © 2026 CZREdge®. All rights reserved. Provided for learners of the Automation Engineering course, for education in an isolated lab, without warranty. The cover image is part of the book and is not licensed for reuse.
