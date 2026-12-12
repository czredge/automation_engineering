# Worksheet: test the failure paths

1. Run the tests before mocking the token endpoint. What did `responses` tell you, and why is failing better than quietly calling the real API?
2. List every way `notify.py` can fail: help desk down, ticket missing, chat 503, chat timeout, chat 422. Which ones does a test cover?
3. Run the 422 test against the first version of `notify.py`. What did the code do, and what would that have done in production?
4. Add a test for a ticket with priority `critical`. What should happen? Make the code do it.
5. Record a fixture from the real API, then run the contract tests. What would make them fail, and who would you tell?
6. Make the CI pipeline run the mocked tests on every change, and the live tests once a night.
