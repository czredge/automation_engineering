# P7-V1 · Structured Output from AI Models

Stage 7 · AI Integration · lesson 64 of 88

*Ask a model for JSON and it will usually give you JSON. Usually isn't good enough for an automation. Classify thirty help desk tickets, watch the replies break the way real models break, then add a schema, a retry, a human fallback and server-side structured output, and see why valid still isn't the same as right.*

**Book:** *Automation Engineering*, chapter P7-V1. The chapter explains the lesson and links to its video.

## Goal

Connect to a local model server, validate every reply against a JSON Schema, count failures by kind, retry once with the error, send what's still wrong to a person, use server-side structured output, and tell valid answers from right ones.

## Before you start

- **Builds on:** P2-V14 (structured output), P4-V3 (JSON Schema).
- **Time:** about 3 hours.
- Work inside your practice lab VM (P1-V4).

## Files

This lab needs no files beyond `runs.log`, the log of the lesson's own run: you work with your own system and the commands in the task.

## Your task

**Make a local model classify tickets into a fixed schema, and reject any reply that breaks it.**

Write the schema. Validate every reply, and count the failures by kind. Retry once with the error, and send what's still wrong to a person. Then try structured output, and list the answers that are valid but wrong. If you can, try it with a real local model too.

## Lab walkthrough

`lab-mimic` is in the lab kit; start it as its README says, and point `MODEL_URL` at it. To switch to a real model, change `MODEL_URL` and `MODEL` and nothing else. Check each model's license before using it at work. Real models make these mistakes less often than the stand-in, and the rate changes from model to model, so measure yours with the same counts.

## Safety

Run this lab only in your own practice lab. The companies, people, tickets and data are fictional. Read each script before you run it, and never point an automation at systems or accounts you don't own or don't have written permission to change.
