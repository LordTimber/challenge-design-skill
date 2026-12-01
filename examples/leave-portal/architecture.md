# Leave Portal: architecture

Team: Jonas, Mia, Tim (internal IT) · Status: for approval · Last update: 2026-11-20

## Background

We are a 45-person engineering company. Leave requests are handled in a shared Excel file: an
employee enters the dates, emails their team lead, the team lead approves by email, and HR copies
the days into payroll once a month. This causes mistakes (wrong remaining days, approvals lost in
email) and HR spends about one day per month reconciling the file.

## Requirements

- Employees request leave (vacation, overtime compensation, special leave) and see their
  remaining days.
- Team leads approve or reject; the employee is notified by email.
- A team calendar shows who is away.
- HR exports approved leave to payroll once a month (CSV).
- Login with our existing Microsoft 365 accounts (single sign-on).
- About 45 users today, maybe 60 in three years. Roughly 300 requests per year.

## Architecture

We want a modern, future-proof platform that can grow, and that we might offer to other
companies as a SaaS product later.

**Services** (each with its own PostgreSQL database):
1. `auth-service`: login via Microsoft 365, issues JWTs
2. `user-service`: employees, teams, team leads
3. `leave-service`: requests and balances
4. `approval-service`: approval workflow
5. `notification-service`: emails
6. `reporting-service`: calendar and payroll export

**Communication:** services publish events (`LeaveRequested`, `LeaveApproved`, …) on Apache Kafka.
A GraphQL gateway combines the services for the frontend.

**Frontend:** React single-page app.

**Infrastructure:** our own Kubernetes cluster (3 nodes) on rented cloud VMs, Helm charts per
service, GitOps deployment with Argo CD, monitoring with Prometheus and Grafana, central logging
with Loki.

**Why microservices:** services can be scaled and deployed independently, teams can work in
parallel, and a failure in one service does not take down the whole system. The team also wants
to gain experience with Kubernetes and Kafka.

## Team and timeline

- Jonas, Mia and Tim work on the portal about 50 % of their time; the rest is regular IT support.
- None of us has run Kubernetes or Kafka in production yet; Mia has used Docker.
- Plan: 4 months to go-live.
  - Month 1: cluster, Kafka, CI/CD, auth-service
  - Month 2: user-service, leave-service
  - Month 3: approval-service, notification-service, frontend
  - Month 4: reporting-service, tests, go-live

## Operations

The three of us run the platform ourselves after go-live. Updates for Kubernetes, Kafka and the
databases are planned once per quarter.

## Open points

- Rules for remaining days (part-time, carry-over to next year, special leave) still need to be
  clarified with HR. We will add them to `leave-service` once they are known.
