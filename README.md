# env-drift demo

A small order service, here to show that the env-drift check works in a
repository it has never seen: copy two files into `.chainguard/ci/` and it runs
on the next pull request.

The service reads `PORT` and `DATABASE_URL`, and `.env.example` documents both.
