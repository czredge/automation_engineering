# Worksheet: deploying automations in containers

**Task:** package the integration and its worker as containers with health checks.

1. List what your workers need: dependencies, config, secrets, data that must survive, and what "healthy" means for each.
2. Write the Dockerfile: pinned dependencies, a non-root user, a health check.
3. Write `compose.yaml`: config through the environment, secrets as files, a volume for anything that must survive, a restart policy.
4. Prove it: both healthy; recreate the containers and show no data was lost; stop a dependency (the broker) and show they recover on their own; restart Docker and show they come back.
5. Run an end-to-end request and your verify script after all that.

**Hand in:** Dockerfile, compose.yaml, and the output of step 4 and 5.
