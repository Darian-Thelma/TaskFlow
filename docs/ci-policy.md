# Flaky test policy

A flaky test passes and fails on the same code. This policy says what the team
does about one. The automatic steps describe how the pipeline should behave.
They are not built in this repository yet.

## What I observed

I added a test that depends on the clock and fails about 1 time in 4.

- On my laptop it failed 8 times out of 20.
- On GitHub I ran the same commit 4 times. 2 of the 8 test jobs failed, so 2 of
  the 4 runs were red (pull request 13).

The code never changed, so a red result told me nothing. The easy reaction is to
press "re-run" until it is green. A team that does this stops trusting the
pipeline, and will also ignore a red result caused by a real bug.

## The rules

| Question | Rule | Why |
|---|---|---|
| How is it detected? | The pipeline retries a failed test once. If it then passes on the same commit, it is recorded as flaky. | Same code with two results is the definition of flaky. One retry is enough to see it. More retries would hide real bugs that only happen sometimes. |
| When is it quarantined? | After 2 flaky results within 14 days. | One could be a network problem on the machine. Two is a pattern. |
| What happens automatically? | The test moves to a separate job that still runs but cannot block a merge. An issue is opened with the test name and links to the failed runs. | Other people can keep working, and we keep collecting evidence. |
| Who owns the fix? | The last person who changed the test. If they have left, the team that owns the code. The name goes on the issue within 1 working day. | One named person fixes things. "Everyone" usually means no one. |
| When does it expire? | After 14 days. The test is then fixed or deleted. The team lead can add 7 days once, with a written reason. | Long enough to fit normal work, short enough that nobody forgets it. |
| How does it come back? | It must pass 50 times in a row. | A test that fails 1 time in 4 has almost no chance of passing 50 times by luck. One that fails 1 time in 20 still has about an 8% chance, so we keep watching it. |
| Is there a limit? | At most 3 tests in quarantine. Above that, fixing them comes before new features. | Every quarantined test is something we no longer protect. |

## Exception

Tests for security, payments or data loss are never quarantined. They keep
blocking merges until they are fixed, because missing a real failure there costs
more than the delay.
