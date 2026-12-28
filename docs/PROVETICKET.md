# ProveTicket

An AI ticket reviewer for Jira. It catches incomplete tickets before development starts, so developers don't have to guess what to build.

> **Public showcase version.** This is a demo version, not the one used inside any company. All tickets and names here are examples.

## What each ticket needs

| Ticket type | Must have | Good to have |
|-------------|-----------|--------------|
| **Story** | Goals, user context, user stories, functional requirements, acceptance criteria, success metrics, scope | Out of scope, dependencies, edge cases, open questions |
| **Feature** | Problem, outcome, scope, acceptance criteria, success | Out of scope, dependencies, user, risks |
| **Bug** | Description, steps to reproduce, expected, actual, environment | Screenshots |
| **Task** | Goal, done when, scope | None |

Other ticket types, such as Spikes, are skipped.

## How it works

1. Jira Automation calls the service when a ticket moves to To Do.
2. Simple rules look for each required section, including common other names for it.
3. If the ticket has enough text but a section still seems missing, Gemini checks whether it is covered in other words. Complete tickets and near-empty tickets never use AI, which keeps the cost low.
4. It comments on the ticket with exactly what to add, and can send a Slack message.
5. It does not repeat itself if it has already commented on that ticket.

It never changes a ticket's status or fields.

## Example

A bug ticket that only says "Checkout broken somehow." gets this comment:

> Your ticket is missing a few things that we need for quality before the developer starts. Please add:
> - **Description** (what is wrong?)
> - **Steps to reproduce** (how can someone hit this?)
> - **Expected** (what should happen?)
> - **Actual** (what happens instead?)
> - **Environment** (where did you see it?)

See ten examples like this with no keys and no internet:

```bash
PYTHONPATH=src python scripts/demo_ticket_checks.py
```

## Where the code is

- [src/provepr/prd_gate.py](../src/provepr/prd_gate.py): the checklists, scoring and comment text
- [src/provepr/prd_gate_ai.py](../src/provepr/prd_gate_ai.py): the Gemini check for unclear cases
- [tests/test_prd_gate.py](../tests/test_prd_gate.py): the tests
