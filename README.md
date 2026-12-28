# PassGuard: Password Strength Checker

A command-line Python tool that rates a password as Weak, Medium or Strong
and explains how to improve it.

## Features
- Checks length, lowercase, uppercase, digits and symbols
- Rejects common passwords, including  disguises like `Password123!`
- Detects patterns like `aaa`, `1234` and `qwer`
- Hides input while typing and never saves the password
- Includes automated tests

## How to Run
```
python3 passguard.py
```

## How to Test
```
python3 test_passguard.py
```

## Limitations
The common password list is very small, so a Strong rating does not
guarantee that a password is safe.

## Legal and Ethical Note
Scanning or attacking systems you do not own, or do not have written
permission to test, is illegal. This project only runs on your own machine.
Test it with sample passwords only.

## Internship

This project was built during the remote [cybersecurity internship](https://www.skill-me-intern.in/internships/cybersecurity?utm_source=github&utm_medium=readme&utm_campaign=project_readme) at [SkillMe](https://www.skill-me-intern.in/?utm_source=github&utm_medium=readme). Each weekly milestone was reviewed and approved by the SkillMe team.

[![SkillMe cybersecurity internship](https://img.shields.io/static/v1?label=SkillMe&message=cybersecurity%20internship&color=4f46e5)](https://www.skill-me-intern.in/portfolio.html?student_id=3837)

Verified Proof of Work: https://www.skill-me-intern.in/portfolio.html?student_id=3837
