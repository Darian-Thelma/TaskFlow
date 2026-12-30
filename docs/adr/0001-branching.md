# ADR 0001: Branching model

Status: accepted

## Context

We ship a web service that changes often. We also maintain an on-premises
version for two customers who are on older releases. They need fixes, but
cannot always move to the newest version.

## Decision

We use trunk-based development. All work goes into `main` through short-lived
branches and pull requests. The web service is always released from `main`.

For each older version a customer still runs, we keep one release branch, for
example `release/1.4`. A fix goes into `main` first, and is then copied to the
release branch with `git cherry-pick`. No new features go into release
branches. We delete a release branch when no customer uses it any more.

## Alternatives

- **Trunk only, no release branches.** Simplest, but customers on old versions
  could only get a fix by upgrading to everything new.
- **GitFlow.** It handles releases well, but its long-lived `develop` branch
  delays merging and causes bigger conflicts. That is too heavy for a web
  service that is released often.
- **One permanent branch per customer.** Easy at first, but the branches drift
  apart until each customer has a different product.

## Negative consequences

- Every fix for an old version is extra work: it must be copied and tested
  again on each release branch.
- Someone can forget to copy a fix, so an old version stays broken.
- Old code drifts away from `main`, so copying gets harder over time.
- Unfinished work reaches `main` early, so we need good tests and feature
  flags to hide it.
