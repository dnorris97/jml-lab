"""LEAVER: anyone terminated in HR loses their account and every department group.

This one is yours to build. The steps are below, in order. Look at joiner.py and
mover.py: you've already used every piece you need.
"""
from jml_common import hr_employees, ak_users, ak_set_active, ak_remove_from_group, user_groups

accounts = ak_users()

for emp in hr_employees():
    # TODO 4: skip anyone who is NOT terminated.  (emp["terminated"] is True or False)

    # TODO 5: find their account with accounts.get(emp["email"]). If there isn't one, skip them.

    # TODO 6: if their account is still active (user["is_active"]), turn it off:
    #         ak_set_active(user, False)

    # TODO 7: take away every group they're in. user_groups(user) lists them.
    """LEAVER: anyone terminated in HR loses their account and every department group."""
from jml_common import hr_employees, ak_users, ak_set_active, ak_remove_from_group, user_groups

accounts = ak_users()

for emp in hr_employees():
    # TODO 4: skip anyone who is NOT terminated
    if not emp["terminated"]:
        continue

    # TODO 5: find their account, skip if there isn't one
    user = accounts.get(emp["email"])
    if user is None:
        continue

    if user["is_active"] or user_groups(user):
        print(f"Leaver: {emp['name']}")

    # TODO 6: turn the account off if it's still active
    if user["is_active"]:
        ak_set_active(user, False)

    # TODO 7: remove every group they're in
    for group in user_groups(user):
        ak_remove_from_group(user, group)
    pass

print("Leaver done.")
