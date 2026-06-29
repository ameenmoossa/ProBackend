"""Temporary placeholder to unblock imports during environment issues.

This project currently imports Motor in `app/database/session.py`.
If Motor import/initialization causes environment-level crashes,
we provide safe stubs here.

Do not keep this permanently; replace once runtime is stable.
"""

class DummyDB:
    pass

def get_db():
    return DummyDB()

