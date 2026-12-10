# Lab: training users and driving adoption

Get the people who must use the automation to actually use it, and measure whether they do.

```bash
python adoption.py                               # did each manager answer on their pre-start ticket?
python last_chat.py managers                     # what managers actually see
python prestart.py hr_export_tonight.csv         # with the rewritten message
python script_time.py example_demo_script.md     # how long the demo's spoken part takes
python reply.py <ticket> jo.martin "Scanner. Warehouse-Ops drive."   # stands in for a manager answering in the help desk portal
```

**What the video shows**
- **Adoption is a measure, not a feeling:** `adoption.py` counted 0 of 3 answered in the first week.
- **Ask why:** the manager didn't know what "Reply on HD-561" meant, or what to send.
- **The message is the training:** the rewritten message says why, where (a link), what to send, an example, and the deadline. Most people will never read the guide.
- **One page, two minutes:** `example_user_guide.md` (181 words) for managers and HR; `example_demo_script.md` for a shift managers' meeting, with a real message and a real answer.
- **A champion and a feedback loop:** a manager who's used it shows the others; feedback goes to #it-ops, and adoption is checked weekly.

The replies in the lab are role-played (one manager, one day). In a real pilot, measure across all managers for weeks. People, links and data are fictional.
