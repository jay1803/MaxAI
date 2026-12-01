"""Offline tests for issue_guard.py. Run: python3 -m unittest test_issue_guard.py"""
import unittest

from issue_guard import canonical, classify


def issue(key, title, state="Todo", typ="unstarted", desc="", links=(), comments=(), parent=None):
    return {"identifier": key, "title": title, "description": desc,
            "state": {"name": state, "type": typ},
            "parent": {"identifier": parent} if parent else None,
            "attachments": {"nodes": [{"url": u} for u in links]},
            "comments": {"nodes": [{"body": b} for b in comments]}}


MSG = "https://team.example.com/archives/X1/p100?thread_ts=99.1&cid=X1"


class Canonical(unittest.TestCase):
    def test_same_thread_matches_however_copied(self):
        self.assertEqual(canonical(MSG), canonical("https://TEAM.example.com/archives/X1/p100/?thread_ts=99.1"))

    def test_markdown_paren_trimmed(self):
        self.assertEqual(canonical(MSG + ")"), canonical(MSG))

    def test_web_mail_thread_ignores_account_index(self):
        a = canonical("https://mail.example.com/mail/u/0/#inbox/AbC123")
        b = canonical("https://mail.example.com/mail/u/1/#all/AbC123")
        self.assertEqual(a.split("#")[1], b.split("#")[1])


class Classify(unittest.TestCase):
    def test_open_same_source_in_comment_means_update(self):
        pool = [issue("PROJ-123", "Something else", comments=[f"see [msg]({MSG})"])]
        verdict, _ = classify(pool, [MSG], [], "Reply to pricing", set(), set())
        self.assertEqual(verdict, "UPDATE PROJ-123")

    def test_closed_same_source_means_reopen(self):
        pool = [issue("PROJ-124", "Old", "Done", "completed", links=[MSG])]
        verdict, _ = classify(pool, [MSG], [], "", set(), set())
        self.assertTrue(verdict.startswith("UPDATE PROJ-124 (closed"))

    def test_similar_title_means_check_until_cleared(self):
        pool = [issue("PROJ-125", "Reply to the pricing page question")]
        verdict, _ = classify(pool, [], [], "Reply to pricing page question from sales", set(), set())
        self.assertEqual(verdict, "CHECK PROJ-125")
        verdict, _ = classify(pool, [], [], "Reply to pricing page question from sales", {"PROJ-125"}, set())
        self.assertEqual(verdict, "CREATE")

    def test_term_in_description_means_check(self):
        pool = [issue("PROJ-200", "Launch tasks", desc="Includes the billing card copy")]
        verdict, _ = classify(pool, [], ["billing card"], "New thing", set(), set())
        self.assertEqual(verdict, "CHECK PROJ-200")

    def test_link_inside_other_language_text(self):
        pool = [issue("PROJ-123", "Other", comments=[f"见{MSG}）：下一步"])]
        verdict, _ = classify(pool, [MSG], [], "", set(), set())
        self.assertEqual(verdict, "UPDATE PROJ-123")

    def test_nothing_similar_means_create(self):
        pool = [issue("PROJ-201", "Quarterly plan")]
        verdict, _ = classify(pool, [MSG], ["refund flow"], "Answer refund flow question", set(), set())
        self.assertEqual(verdict, "CREATE")


if __name__ == "__main__":
    unittest.main()
