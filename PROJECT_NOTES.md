# Workbook answers — Scenario A: Hackathon teams

## 1.1 Problem statement
Students registering for the school hackathon may submit teams that do not meet the team-size or registration requirements, and teams can become too small when a member leaves. This happens during team formation and before the hackathon begins. The scenario rules require 3–5 members per team, one team per student, and registration to close 48 hours before the event. A team that falls below 3 members has 24 hours to find a replacement before cancellation. Goal: 100% of accepted registrations follow these rules.

## 1.2 Requirements
Functional:
1. The system accepts a team only when it has 3–5 members, includes a designer, and registers at least 48 hours before the start.
2. The system rejects a student who is already assigned to another team. (This rule is part of the scenario; the supplied function interface does not store student identities.)
3. If a team has fewer than 3 members, it remains waiting before 24 hours and is cancelled at 24 hours.

Non-functional:
1. Each rule check should complete in under 1 second.
2. The rule functions should return consistent results for all valid inputs and reject invalid input safely.

## 1.3 User stories and acceptance criteria
1. As a student, I want to register a team of 3–5 members with a designer at least 48 hours before the event so that my team can join the hackathon.
   - Given a team has 3 members, includes a designer, and registration is 48 hours before the event
   - When the team is checked
   - Then registration is accepted.

2. As a team member, I want my team to have 24 hours to replace a member who leaves so that we have a chance to remain in the hackathon.
   - Given a team has 2 members and 23 hours have passed since the drop
   - When its status is checked
   - Then its status is "waiting".

3. As an organiser, I want an over-size team to be rejected so that every team follows the team limit.
   - Given a team has 6 members
   - When it tries to register
   - Then the system rejects it and returns False.

## 1.4 Modules and contract
- rules.py — checks registration eligibility and team status; does not store team records or send messages.
- team_data.py — (future module) stores team and student records; does not decide rule outcomes.
- notifications.py — (future module) prepares status notifications; does not decide who is eligible.

Function contract:
- Function: team_status
- Input: members (non-negative integer), hours_since_drop (non-negative number).
- Output: "active" if members >= 3; "waiting" if members < 3 and less than 24 hours have passed; "cancelled" if members < 3 and 24 hours or more have passed.
- If input is wrong: raises ValueError.

## Part 2 — Testing and bug fix
LIMIT_CASES:
- ((3, True, 48), True), # TC1
- ((6, True, 48), False), # TC2

SPECIAL_CASES:
- ((2, 23), "waiting"), # TC3
- ((2, 24), "cancelled"), # TC4

Bug to report and fix:
- File/function: rules.py, team_status
- Incorrect condition in the starter version: `hours_since_drop > 24`
- Test case: members=2, hours_since_drop=24
- Expected: "cancelled"
- Actual before fix: "waiting"
- Fix: change the comparison to `hours_since_drop >= 24`.

Note: the workbook refers to a starter repository's existing bug. That starter repository was not included with the uploaded workbook, so this project uses the boundary bug described above as a clearly documented, reproducible equivalent. The delivered `rules.py` contains the fixed condition.

## Part 3 — GitHub checklist
Create one branch per student. Do not commit directly to main. Aim for at least 6 descriptive commits, for example:
1. `Add project README and scenario notes`
2. `Add hackathon registration rules`
3. `Add limit boundary test cases`
4. `Add special-rule boundary test cases`
5. `Fix team cancellation deadline boundary`
6. `Document team workflow and release`

Open a bug issue using the included template and label it `bug`. Create the fix branch from that issue. Open a pull request with `Closes #<issue-number>`, get a teammate to approve it, and do not merge your own PR. Include at least two review comments beginning with `Must fix`, `Suggestion`, or `Question`, each with a reason. Publish GitHub release `v1.0.0` after merging.

## Part 4 — README
The four required headings and content are in README.md. Replace the four student placeholders with the actual team names and GitHub usernames.

Fix verification: Updated team_status to cancel teams when hours_since_drop >= 24.
