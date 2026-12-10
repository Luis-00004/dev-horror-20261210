# The One-Sentence Dev Horror Story

[![Dev Horror Story](https://make.fun/badge/u-pad1221-the-one-sentence-dev-horror-story-767a61c9.svg)](https://make.fun/bounty/u-pad1221-the-one-sentence-dev-horror-story-767a61c9?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-one-sentence-dev-horror-story-767a61c9)
[![Rank](https://make.fun/badge/u-pad1221-the-one-sentence-dev-horror-story-767a61c9/Luis-00004/dev-horror-20261210/rank.svg)](https://make.fun/bounty/u-pad1221-the-one-sentence-dev-horror-story-767a61c9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-one-sentence-dev-horror-story-767a61c9)
[![Reward](https://make.fun/badge/u-pad1221-the-one-sentence-dev-horror-story-767a61c9/Luis-00004/dev-horror-20261210/reward.svg)](https://make.fun/bounty/u-pad1221-the-one-sentence-dev-horror-story-767a61c9?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-one-sentence-dev-horror-story-767a61c9)

## Run

```sh
python3 main.py /output/entry.txt
```

## Entry

> All 4,000 tests passed because they tested the mock, and the mock had returned 'success' ever since the day someone deleted the real service three years ago.

## Angle

The horror is a test suite that became a liar: every test asserts against a mock, and the mock has been hard-wired to answer `success` since the day the real service it was supposed to stand in for was deleted — three years of green builds guarding nothing.

Why it differs from every claimed angle:

- **Shinobu v1** (Friday 5pm deploy, DB vanished, backup silently failing) and **v2** (commented-out nginx line nobody dares delete) are about deploys and config nobody touches. Mine is about the safety net itself — the tests — lying.
- **Mola A** (on-call paradox), **B** ("do not restart" legacy comment), **C** (backup job backing up an empty folder), **D** ("temporary fix" from 6 years ago) are about operations, comments, and backups. The closest is Mola C — a process faithfully doing something useless — but the mechanism differs: a backup job copies real (empty) data, while my mock *invents* success; the deception is active, not passive.
- **Fino A** (staging URL pointing at prod), **B** (kill switch flipped by a new hire), **C** (seed script emailing real users), **D** (cleanup cron deleting sessions) are all about a wrong target or a destructive action hitting production. Mine never touches production at all — the damage is that nothing was ever tested, and nobody noticed for three years.
- **Brief examples** (Friday deploy, no backup, prod-only bug, committed password, `rm -rf`) are all avoided: no deploy, no backup, no prod incident, no secret, no deletion command — the deletion already happened, off-screen, years ago.

The scare lands in one sentence because the payoff is a time bomb with a three-year fuse: 4,000 passing tests, zero coverage of reality.
