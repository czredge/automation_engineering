# P1-V10 · Cloud Fundamentals

**Stage 1: Systems Foundations** · Lesson 10 of 88

> "The cloud" is someone else's computers, wired together in ways you need to understand. Move the shop application to the cloud on paper, and diagram every dependency it has.

## Goal

Explain what the cloud is, who secures what under shared responsibility, and the cloud versions of compute, networks, storage and identity, using AWS names with the Azure equivalents.

## Before you start

- **Builds on:** P1-V6 (subnets), P1-V8 (identity), P1-V9 (the shop application)
- **Time:** about 1.5 hours
- Work inside your practice lab VM (P1-V4).

## Your task

**Diagram a small cloud application and its dependencies.**

No cloud account is needed. Draw a VPC with a public subnet for the web server and a private subnet for the database. Add object storage for product images, and the security group rules between the tiers.

Mark which parts the provider secures and which parts you secure. Then list each component's dependencies, and where its logs would come from.

## Lab files

None needed: this lesson uses the practice lab you already have.

## Lab walkthrough

Draw by hand or with any diagram tool; diagrams.net (draw.io) has AWS and Azure icon sets. A complete diagram shows the VPC's address range, both subnets with their ranges, the internet route only on the public subnet, the security group rules on the arrows (443 from anywhere to the web server, 5432 from the web server's security group to the database), the bucket, and the role that lets the web server read it. For logs, list the web server's access log, the database's log, the bucket's access logs if turned on, and CloudTrail for every change to the setup.

If you open a free-tier account later, set a billing alarm and protect the root account with MFA first.

## The full lesson

The video lesson and the full written chapter are in the book *Automation Engineering: The Companion Book to the Video Course*. **[Get the book](https://payhip.com/b/OuZG2)**.

*Lab use only: all data is fictional. Read each script before you run it, and never run these files against systems or accounts you don't own or have written permission to change.*

---

[← P1-V9](../p1v9/) · [All lessons](../README.md) · [P1-V11 →](../p1v11/)
