---
name: release
description: Prepare a new release of the prices package, with tests, version number, changelog and tag.
argument-hint: "[version]"
disable-model-invocation: true
---

Prepare release $ARGUMENTS.

1. Check that you are on `main`, that it is up to date and that nothing is uncommitted. If not, stop and say so.
2. Run all the tests. If any fail, stop and show them.
3. Change the version in `prices/__init__.py`.
4. Add the changes since the last tag to `CHANGELOG.md`, written for users.
5. Commit with the message `Release $ARGUMENTS`.
6. Create the tag `v$ARGUMENTS`.
7. Do not push. Show a summary, and ask a member of the team to push.
