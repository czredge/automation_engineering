# P2-V9 · How AI Works

Stage 2 · Automation and AI · lesson 21 of 88

*AI is not one thing. See the difference between AI that sorts data and AI that writes text, and why it matters when you decide whether to trust the output.*

**Book:** *Automation Engineering*, chapter P2-V9. The chapter explains the lesson and links to its video.

## Goal

Tell AI, machine learning, generative AI and LLMs apart, explain training and inference, and compare a classifier with a text generator: what each outputs, how each fails, and how to check it.

## Before you start

- **Builds on:** AI Basics (the field guide), P2-V2 (Python).
- **Time:** about 2 hours.
- Work inside your practice lab VM (P1-V4).

## Files

The lab uses these files. Some come with this folder; others you create as you work through the task.

- `classify_logs.py`

`runs.log` holds the full log of the lesson's own run, so you can compare your output with it.

<!-- Maintainers: the book names the files above. Add the ones the kit provides, and list any extra files here. -->

## Your task

**Compare a classification task with text generation.**

Run `classify_logs.py` in your lab VM. Record the accuracy, and the label and confidence for each new line. Add three log lines of your own, including one unlike anything in the training data, and note what happens.

Then ask an AI assistant to classify the same lines as benign or suspicious and explain why. Compare the two: which was easier to check, which explained itself better, and where each could be wrong.

## Lab walkthrough

`classify_logs.py` uses scikit-learn (TF-IDF features and logistic regression) with a fixed random seed, so you should get exactly the lesson's numbers: accuracy 1.00, then 0.95 suspicious, 0.91 benign and 0.58 benign. Install scikit-learn with `sudo apt install python3-sklearn`, or `pip install scikit-learn` in a virtual environment. Your own unfamiliar line will probably also get a low-confidence label; that is the point to notice.

## Safety

Run this lab only in your own practice lab. The companies, people, tickets and data are fictional. Read each script before you run it, and never point an automation at systems or accounts you don't own or don't have written permission to change.
