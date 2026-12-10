# P2-V9 · How AI Works

**Stage 2: Automation and AI** · Lesson 21 of 88

> AI is not one thing. See the difference between AI that sorts data and AI that writes text, and why it matters when you decide whether to trust the output.

## Goal

Tell AI, machine learning, generative AI and LLMs apart, explain training and inference, and compare a classifier with a text generator: what each outputs, how each fails, and how to check it.

## Before you start

- **Builds on:** AI Basics (the field guide), P2-V2 (Python)
- **Time:** about 2 hours
- Work inside your practice lab VM (P1-V4).

## Your task

**Compare a classification task with text generation.**

Run `classify_logs.py` in your lab VM. Record the accuracy, and the label and confidence for each new line. Add three log lines of your own, including one unlike anything in the training data, and note what happens.

Then ask an AI assistant to classify the same lines as benign or suspicious and explain why. Compare the two: which was easier to check, which explained itself better, and where each could be wrong.

## Lab files

None needed: this lesson uses the practice lab you already have.

## Lab walkthrough

`classify_logs.py` uses scikit-learn (TF-IDF features and logistic regression) with a fixed random seed, so you should get exactly the lesson's numbers: accuracy 1.00, then 0.95 suspicious, 0.91 benign and 0.58 benign. Install scikit-learn with `sudo apt install python3-sklearn`, or `pip install scikit-learn` in a virtual environment. Your own unfamiliar line will probably also get a low-confidence label; that is the point to notice.

## The full lesson

The video lesson and the full written chapter are in the book *Automation Engineering: The Companion Book to the Video Course*. **[Get the book](https://payhip.com/b/OuZG2)**.

*Lab use only: all data is fictional. Read each script before you run it, and never run these files against systems or accounts you don't own or have written permission to change.*

---

[← P2-V8](../p2v8/) · [All lessons](../README.md) · [P2-V10 →](../p2v10/)
