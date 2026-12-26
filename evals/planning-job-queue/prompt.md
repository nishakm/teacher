---
tags: [skill-creator]
max_turns: 40
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

I need to plan moving our report generation out of the web request, it takes 40s and times out. Flask app, postgres, about 200 reports a day. I keep hearing 'use a queue' but don't really get queues, so help me understand it while we plan this
