# Module 2: Applications and Integration

**Time:** about 8 hours · **Exam weight:** 20%, the largest domain (about 12 of the 60 scored questions) · **Last checked:** 16 December 2026

This module is about the code around Claude: sending a request, reading what comes back, and coping when something goes wrong.

## By the end you will be able to

| Exam skill | You can | Lessons |
|---|---|---|
| Messages API Mechanics | Build requests, read content blocks and act on every stop reason | [1](lessons/1-messages-api.md), [2](lessons/2-streaming.md), [4](lessons/4-files-images-and-json.md), [5](lessons/5-caching-and-batches.md) |
| Integration Resilience | Tell temporary failures from permanent ones, retry sensibly and fall back | [2](lessons/2-streaming.md), [3](lessons/3-errors-and-retries.md), [4](lessons/4-files-images-and-json.md) |
| Application Boundary and Surface Behavior | Say what Claude sees on each surface, and what your app must supply | [6](lessons/6-surfaces-and-boundaries.md) |
| Configuration and SDLC Integration | Pin models, version prompts, share settings and test changes in CI | [7](lessons/7-configuration-and-ci.md) |

## How to work through it

1. Read lessons 1 to 3, then do the [lab](lab/README.md). Allow about 4 hours.
2. Read lessons 4 to 7. Allow about 2½ hours.
3. Take the [quiz](quiz.md) without notes. Aim for 12 out of 15.
4. Reread the lessons for anything you missed. Keep the [revision sheet](cheatsheet.md) to hand when you build.

**You need:** Python 3.10 or later, and comfort with functions, classes and exceptions. The lab runs without an API key. To try the lesson snippets you need a Claude API key, which is billed separately from a Claude subscription.
