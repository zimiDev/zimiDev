# Education management engineering case study

**Scope:** a public-safe description of education-management software engineering. This is not the production source code, a security audit, or a claim about customer usage. Implementation examples below are based on the publicly documented mock LMS frontend, not production records.

## Problem

An education center needs to coordinate registration, enrollments, schedules, attendance, payments, debt and monthly reporting across branches and staff roles without mixing financial or access-control responsibilities.

## Engineering approach

- **API boundary:** a single frontend adapter supports in-browser mock requests and a separately configured HTTP backend.
- **Domain logic:** isolate billing and accounting calculations from interface components so rules can be regression-tested.
- **Access control:** distinguish branch-scoped and role-scoped workflows; enforce authorization on the backend, not only in the UI.
- **Data and release hygiene:** use migrations, reproducible environments and automated checks. Keep production credentials and personal information out of public artifacts.

## Verification evidence

The public prototype documents TypeScript checking, Vitest billing/workflow tests and Playwright browser verification scripts. These are verification mechanisms, not proof that all current production deployments pass them. No unverified uptime, user count, revenue, or performance claims are made.

## My engineering focus

I work with Python/FastAPI, PostgreSQL and React in education-management systems. My focus is maintainability, permission boundaries, financial workflow correctness, and reproducible development. The production repositories and customer data are not part of this public case study.

## Next steps

Publish measured technical results only after a reproducible test and approval to disclose them; prepare a fully synthetic demonstration separately from the private business system.
