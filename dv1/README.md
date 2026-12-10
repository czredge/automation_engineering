# D-V1 · How Data Systems Fit Together

Module · Data Engineering Essentials · lesson 82 of 88

*Every app writes data, and someone always wants a report from it. See why running reports on the app's own database hurts, what a pipeline is made of, and where batch and streaming fit, using a real shop database with two million orders.*

**Book:** *Automation Engineering*, chapter D-V1. The chapter explains the lesson and links to its video.

## Goal

Explain why reports shouldn't run on an application's database, describe the four parts of a pipeline, choose between batch and streaming, and name an owner for each step.

## Before you start

- **Builds on:** P1-V9 (applications and databases), P2-V2 (Python reports).
- **Time:** about 2 hours.
- **Needs:** database in Docker Compose; see the module opener.
- Work inside your practice lab VM (P1-V4).

## Files

This lab needs no files beyond `runs.log`, the log of the lesson's own run: you work with your own system and the commands in the task.

## Your task

**Draw the data flow for the lab app, from the orders table to a daily sales report.**

List the application's tables, then time a report query on the application database and compare it with a normal request. Draw the four parts, from the orders table to a daily sales report, and write down who owns each step and how often it runs.

## Lab walkthrough

The full log is in `runs.log`. The two million older orders were loaded into the lab earlier as a fictional "history import", without order items, while today's orders come from the running shop; that gap returns in D-V5. Query timings depend on the machine and on what is cached: the same report took between about 470 and 710 ms in the lab. In your Compose lab, run the queries with `docker compose exec` on the database container, as the module opener explains.

## Safety

Run this lab only in your own practice lab. The companies, people, tickets and data are fictional. Read each script before you run it, and never point an automation at systems or accounts you don't own or don't have written permission to change.
