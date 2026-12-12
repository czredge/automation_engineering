# P1-V10 · Cloud Fundamentals

Stage 1 · Systems Foundations · Lesson 10 of 88

*"The cloud" is someone else's computers, wired together in ways you need to understand. Move the shop application to the cloud on paper, and diagram every dependency it has.*

**Video:** this lesson's video is linked from chapter P1-V10 of the [*Automation Engineering* companion book](https://payhip.com/b/OuZG2).

## Goal

Diagram the shop application in the cloud, with its security boundaries, dependencies, and logs.

## Before you start

**Builds on:** P1-V6 (subnets), P1-V8 (identity), P1-V9 (the shop application)

**Before you start:** Lab folder `p1v10` (no cloud account needed). Time: about 1.5 hours.

## Files

No files: this lab uses your own practice lab.

## Steps

1. Draw a VPC (an Azure virtual network) with the range `10.0.0.0/16`.
2. Add a public subnet, `10.0.1.0/24`, with the web server, and a private subnet, `10.0.2.0/24`, with the database.
3. Add object storage for product images: an S3 bucket, or Azure Blob Storage.
4. Add the security group rules between the tiers:
 
| Rule | From | To | Port |
|---|---|---|---|
| Web traffic | Internet | Web server | 443 |
| Database | Web server's security group | Database | 5432 (PostgreSQL) |
5. Give the web server a role (an Azure managed identity) that may read the images bucket, and nothing else.
6. Mark each part: provider secures (data centers, hardware, virtualization) or you secure (operating system, application, data, access).
7. Under the diagram, list each component's dependencies and where its logs would come from. For example: database, depends on the private subnet and its security group; logs from the database engine. All API calls are logged in CloudTrail or the Azure Activity Log.

## You're done when

- [ ] Your diagram has both subnets, the bucket, the rules, and the role.
- [ ] Every part is marked provider or you.
- [ ] Every component has its dependencies and log sources listed.

## If it doesn't work

- **Not sure where a log comes from.** Start with the control plane: every API call appears in CloudTrail or the Activity Log. Then add each service's own logs.
- **Your rule allows the database from `0.0.0.0/0`.** That's the classic mistake. Allow only the web server's security group.

## Safety

Run this lab only in your own practice lab. The names, addresses, and data are fictional. Read every script before you run it: the lab files are teaching examples, some deliberately broken, and some change accounts or settings. Never point them at systems or accounts you don't own or have written permission to change.

---

[← p1v9](../p1v9/) · [All lessons](../README.md) · [p1v11 →](../p1v11/)
