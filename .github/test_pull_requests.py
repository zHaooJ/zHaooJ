import tempfile
import unittest
from pathlib import Path

from pull_requests import END, START, by_project, dashboard, public_pulls, update


def pull(n, name="example/one", state="OPEN", visibility="PUBLIC"):
    return dict(id=f"PR_{n}", number=n, state=state, isDraft=False,
                title=f"Change {n}", createdAt=f"2026-01-{n:02d}T17:00:00Z",
                repository=dict(nameWithOwner=name, visibility=visibility))


def page(nodes, total, cursor=None):
    return {"user": {"pullRequests": {
        "totalCount": total, "nodes": nodes,
        "pageInfo": {"hasNextPage": bool(cursor), "endCursor": cursor}
    }}}


class ProfileTests(unittest.TestCase):
    def test_all_repositories_and_only_ten_latest_public_prs(self):
        batch = [pull(14, visibility="PRIVATE"), pull(13, visibility="INTERNAL"),
                 pull(12, "new/repo"), pull(11, state="MERGED"), pull(10, state="CLOSED")]
        pages = iter([page(batch, 14, "next"), page([pull(i) for i in range(9, 0, -1)], 14)])
        prs = public_pulls(lambda _: next(pages))
        self.assertEqual(len(prs), 12)
        self.assertEqual(by_project(prs)["example/one"], {"OPEN": 9, "MERGED": 1, "CLOSED": 1})
        text = dashboard(prs)
        self.assertIn("https://github.com/new/repo/pulls?", text)
        self.assertIn("| 12 | 1 | 10 | 1 |", text)
        self.assertEqual(text.count("<tr><td>"), 10)
        self.assertIn("2026-01-13", text)
        self.assertNotIn("Change 14", text)
        self.assertNotIn("Change 13", text)
        self.assertNotIn("Change 2<", text)
        self.assertLess(text.index("Change 12"), text.index("Change 3"))

    def test_keep_authored_text_and_refresh_status(self):
        with tempfile.TemporaryDirectory() as root:
            path = Path(root) / "README.md"
            before = "精选贡献\n\n" + START
            after = END + "\n\n活动图\n"
            path.write_bytes((before + "\n\n" + after).encode())
            pr = pull(2)
            pr.update(title=f'fix | <img src="x">\n{END}', isDraft=True)
            update(path, [pr])
            first = path.read_bytes()
            self.assertIn("⚪&nbsp;草稿", first.decode())
            self.assertIn("&lt;img", first.decode())
            update(path, [pr])
            self.assertEqual(first, path.read_bytes())
            pr.update(state="MERGED", isDraft=False)
            update(path, [pr])
            new = path.read_bytes().decode()
            self.assertTrue(new.startswith(before) and new.endswith(after))
            self.assertIn("| 1 | 1 | 0 | 0 |", new)
            self.assertNotIn("⚪&nbsp;草稿", new)
            self.assertIn("🟣&nbsp;已合并", new)

    def test_bad_markers_or_partial_data_abort(self):
        with tempfile.TemporaryDirectory() as root:
            path = Path(root) / "README.md"
            for text in ("manual", START + START + END, END + START):
                path.write_bytes(text.encode())
                with self.assertRaises(ValueError):
                    update(path, [pull(1)])
                self.assertEqual(path.read_bytes(), text.encode())
        with self.assertRaises(RuntimeError):
            public_pulls(lambda _: page([pull(2)], 2))
        with self.assertRaises(RuntimeError):
            dashboard([])
