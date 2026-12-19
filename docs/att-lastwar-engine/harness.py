"""Offline policy examples. Input flags represent evidence checked elsewhere."""
import unittest
from dataclasses import dataclass, replace


@dataclass(frozen=True)
class Sample:
    authorized: bool = False
    republication_allowed: bool = False
    free: bool = False
    authenticated: bool = False
    fresh: bool = False
    server: str = ""
    tag: str = ""
    expected: int = 0
    ids: tuple = ()
    identities_resolved: bool = False
    fields_complete: bool = False


def evaluate(s):
    if not all(flag is True for flag in (
        s.authorized, s.republication_allowed, s.free, s.authenticated, s.fresh
    )):
        return "BLOCK"
    if (s.server, s.tag) != ("2052", "DeSo"):
        return "BLOCK"
    if type(s.expected) is not int or s.expected <= 0 or len(s.ids) != s.expected:
        return "BLOCK"
    if any(not isinstance(i, str) or not i.strip() or i != i.strip() for i in s.ids):
        return "BLOCK"
    if len(set(s.ids)) != s.expected or s.identities_resolved is not True:
        return "BLOCK"
    return "REVIEW" if s.fields_complete is True else "PARTIAL"


class PolicyTests(unittest.TestCase):
    good = Sample(authorized=True, republication_allowed=True, free=True,
                  authenticated=True, fresh=True, server="2052", tag="DeSo",
                  expected=2, ids=("p1", "p2"), identities_resolved=True,
                  fields_complete=True)

    def test_missing_evidence(self):
        self.assertEqual(evaluate(Sample()), "BLOCK")

    def test_blockers(self):
        for change in (
            dict(authorized=False), dict(republication_allowed=False),
            dict(free=None), dict(authenticated=False), dict(fresh=False),
            dict(server="2051"), dict(tag="OTHER"), dict(expected=3),
            dict(expected=0, ids=()), dict(ids=("p1", "p1")),
            dict(ids=("p1", " ")), dict(identities_resolved=False)
        ):
            with self.subTest(change=change):
                self.assertEqual(evaluate(replace(self.good, **change)), "BLOCK")

    def test_missing_activity(self):
        self.assertEqual(evaluate(replace(self.good, fields_complete=False)), "PARTIAL")

    def test_repeatable_review(self):
        self.assertEqual([evaluate(self.good) for _ in range(2)], ["REVIEW"] * 2)


if __name__ == "__main__":
    unittest.main(verbosity=2)
