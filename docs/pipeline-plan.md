# Making a slow pipeline faster

## The plan: from 42 minutes to under 12

Today: checkout 3 min, dependencies 9 min, tests 22 min, image build 8 min.
The changes are in order of return on effort. The effort and the savings are
estimates until each change has been measured.

| # | Change | Effort | Before | After | Saving |
|---|---|---|---|---|---|
| 1 | Shallow checkout (latest commit only) | 5 minutes | 3 min | 0.5 min | 2.5 min |
| 2 | Cache the dependencies | 30 minutes | 9 min | 1 min | 8 min |
| 3 | Cache the image layers | 30 minutes | 8 min | 2 min | 6 min |
| 4 | Split the tests over 4 machines | 1 day | 22 min | 6 min | 16 min |
| | **Total** | | **42 min** | **9.5 min** | **32.5 min** |

Splitting the tests saves the most time, but it is last because it needs the
most work. The first three changes alone only reach 25.5 minutes, so all four
are needed.

| # | Risk | How to check the saving |
|---|---|---|
| 1 | Jobs that need the full history, such as the release job, would break. Keep full history there. | Compare the checkout step before and after. |
| 2 | An old cache could hide a missing or changed package. The cache key must come from the requirements files. | Run twice without changing the requirements, and compare the install step. |
| 3 | Old base layers could miss security updates. Do one build a week without the cache. | Change only source code, and compare the build step. |
| 4 | Tests that depend on each other can fail when separated, and coverage must be combined from all machines. | Compare the slowest test job, and check that the total number of tests is unchanged. |

## What I changed in my own pipeline

I measured each step first. The tests took 2 seconds, but installing packages
took 8 to 9 seconds in every job.

1. The lint job now installs only `ruff`, not the whole application.
2. The test jobs now install packages with `uv` instead of `pip`.

| | Before | After |
|---|---|---|
| Install step in lint | 9 s | 3 s |
| Install step in test (shard 1 / shard 2) | 8 s / 9 s | 2 s / 5 s |
| lint and format | 16 s | 8 s |
| test (shard 1) | 29 s | 24 s |
| test (shard 2) | 37 s | 28 s |
| build and publish (not changed) | 25 s | 32 s |
| **Whole pipeline** | **1 min 37 s** | **1 min 21 s** |

Before: run 52967218220. After: run 52970493142.

This is one run of each, and GitHub's machines vary. The build job became 7
seconds slower although I did not change it. The install steps are the fairest
comparison, because they are the part I changed.
