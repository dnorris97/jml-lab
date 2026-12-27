What it does: Keeps an identity provider (Authentik) in sync with an HR system (OrangeHRM): new hires get an account and a department group, transfers swap groups, and terminations disable the account and remove its groups.

What it runs on: The scripts use jml_common.py , a helper module the lab provides. It reads employees from the OrangeHRM database and calls the Authentik API.

How I built it: I wrote Python scripts for the three stages of the employee lifecycle: joiner, mover and leaver. The mover script was the hardest for me because, as a Python beginner, I had to write my first loop. I worked through a NameError, a SyntaxError and an IndentationError before I got the loop structured correctly

The bug I fixed: Access creep happens when someone changes departments and gets new access but keeps the old access too, so end up with permissions not needed to perfom their new duties. The original mover script added the new department group without removing anything. For TODO 3, I added a loop that checks each group the person had and removes any that doesn't match their current department.

What I'd improve for a real company: I'd log every account and group change, including who was affected, what changed and when. That way if there was a mistake or an audit we had a paper trail of what took place.

Where I built it: I built this in a personal lab environment, not in production.
