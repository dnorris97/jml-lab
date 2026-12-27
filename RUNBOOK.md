What it does: Keeps Authentik accounts sync'd with HR by creating accounts for new hires, updating groups when people change departments, and disabling accounts and removing groups when they leave.

When to run it: In this lab, I run it by hand from the dashboard. At a real company, I'd schedule it at least daily so new hires have access on time, and trigger the leaver immediately for urgent terminations. Movers would be done by request via a ticket submission.

Before you run it: I check that the HR data is current and correct, especially who is marked as terminated, and review the HR vs Identity tab so I know what should change.

Run order: Joiner first, then mover, then leaver. This follows the employee lifecycle, so accounts exist before their access is changed or removed. For an urgent termination, I'd run the leaver straight away.

How you know it worked: HR vs Identity shows active employees with the correct department group, and terminated employees disabled with no department groups. A second run should make no changes, with no new "New hire:", "Mover:" or "Leaver:" messages.

If it goes wrong: First, I get the HR record corrected so the next run doesn't disable the account again. In the Authentik, I'd go to Directory > Users, open the user and click Activate. I then restore their groups from the Groups tab. I tell the affected person, their manager, HR and the security team, and record what happened.
