import re
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_site as b

SENTINEL = "PRIVATE-SENTINEL-8841"


def copy_skill(dst):
    src = b.SKILL
    dst = Path(dst)
    for rel in ["SKILL.md", "design/2026-10-19-settings-locked", "site/content", "site/pictures", "site/forbidden.txt"] + [
            "references/" + name + ".md" for name in ("commands-and-keyboard", "settings", "agent-access",
                                                      "onboarding-and-help", "layout-and-visual")]:
        s = src / rel
        if not s.exists():
            continue
        t = dst / rel
        t.parent.mkdir(parents=True, exist_ok=True)
        if s.is_dir():
            shutil.copytree(s, t)
        else:
            shutil.copyfile(s, t)
    (dst / "references" / "local.md").write_text("# Private\n\n%s\n" % SENTINEL, encoding="utf-8")
    return dst


class BuildTests(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.skill = copy_skill(self.tmp / "skill")

    def test_current_skill_and_guide_inventory(self):
        current = b.parse_elements((self.skill / "SKILL.md").read_text(encoding="utf-8"))
        rows = b.parse_elements((self.skill / "site/content/guide-16/guide.md").read_text(encoding="utf-8"))
        self.assertEqual([r["num"] for r in current], list(range(1, 24)))
        self.assertEqual(rows, current[:16])
        self.assertEqual([r["num"] for r in rows], list(range(1, 17)))
        self.assertTrue(all(r["ref"].startswith("references/") for r in rows))

    def test_names_file_must_have_16_ordered_rows(self):
        p = self.skill / "site/content/element-names.md"
        good = p.read_text(encoding="utf-8")
        lines = good.rstrip("\n").split("\n")
        for bad in ["\n".join(lines[:-1]) + "\n",
                    "\n".join(lines[:3] + lines[4:]) + "\n",
                    "\n".join(lines[:2] + [lines[3], lines[2]] + lines[4:]) + "\n"]:
            p.write_text(bad, encoding="utf-8")
            with self.assertRaises(b.BuildError):
                b.build(self.skill, self.tmp / "bad")
        p.write_text(good, encoding="utf-8")
        b.build(self.skill, self.tmp / "good")

    def test_plain_names_used(self):
        b.build(self.skill, self.tmp / "o")
        idx = (self.tmp / "o/index.html").read_text(encoding="utf-8")
        self.assertIn("What it means for you", idx)
        self.assertIn('href="elements/command-palette.html"', idx)
        self.assertIn('href="settings.html"', idx)
        self.assertNotIn("chord", idx.lower())
        self.assertNotIn("Switcher ,", idx)
        page = (self.tmp / "o/elements/command-palette.html").read_text(encoding="utf-8")
        self.assertIn("The rule in detail", page)

    def test_local_md_never_appears(self):
        out = self.tmp / "out"
        b.build(self.skill, out)
        for p in out.rglob("*"):
            if p.is_file():
                self.assertNotIn(SENTINEL, p.read_text(encoding="utf-8", errors="ignore"), p)
                self.assertNotIn("local.md", p.read_text(encoding="utf-8", errors="ignore"), p)

    def test_forbidden_string_fails_build(self):
        forbidden = b.load_forbidden(self.skill / 'site' / 'forbidden.txt')
        if forbidden is None:
            forbidden = [SENTINEL]
            (self.skill / "site/forbidden.txt").write_text(SENTINEL + "\n", encoding="utf-8")
        for bad in ["see %s" % f for f in forbidden] + [f.upper() for f in forbidden]:
            (self.skill / "site/content/home.md").write_text("# Home\n\n%s\n" % bad, encoding="utf-8")
            with self.assertRaises(b.BuildError, msg=bad):
                b.build(self.skill, self.tmp / "out2")

    def test_refresh_matches_clean_build_and_preserves_scope(self):
        output = self.skill / "docs"
        self.assertFalse(output.exists())
        b.build(self.skill)
        def snapshot():
            return {f.relative_to(output): f.read_bytes() for f in output.rglob("*") if f.is_file()}
        clean = snapshot()
        self.assertEqual(len(clean), 27)
        for name in ("index.html", "use-with-your-agent.html", "skill.html"):
            page = (output / name).read_text(encoding="utf-8")
            self.assertIn("original 16 elements", page)
            self.assertIn("lists 23", page)
            self.assertIn(b.REPO_URL + "/blob/main/SKILL.md", page)
        for name in ("index.html", "skill.html"):
            listing = (output / name).read_text(encoding="utf-8")
            self.assertEqual(listing.count('<td data-column="#">'), 16)
            self.assertNotIn('<td data-column="#">17</td>', listing)
        page = output / "use-with-your-agent.html"
        page.write_text(page.read_text(encoding="utf-8").replace("lists 23", "lists 16"), encoding="utf-8")
        b.refresh_docs(self.skill)
        self.assertEqual(snapshot(), clean)
        b.refresh_docs(self.skill)
        self.assertEqual(snapshot(), clean)
        page.write_text(page.read_text(encoding="utf-8").replace('href="settings.html"', 'href="unexpected.html"'), encoding="utf-8")
        changed = snapshot()
        with self.assertRaises(b.BuildError):
            b.refresh_docs(self.skill)
        self.assertEqual(snapshot(), changed)

    def test_unexpected_current_inventory_does_not_replace_docs(self):
        b.build(self.skill)
        page = self.skill / "docs/index.html"
        before = page.read_bytes()
        skill = self.skill / "SKILL.md"
        skill.write_text(skill.read_text(encoding="utf-8").replace("| 23 |", "| 24 |"), encoding="utf-8")
        for run in (b.build, b.refresh_docs):
            with self.assertRaises(b.BuildError):
                run(self.skill)
            self.assertEqual(page.read_bytes(), before)

    def test_deterministic(self):
        a, c = self.tmp / "a", self.tmp / "c"
        b.build(self.skill, a)
        b.build(self.skill, c)
        fa = sorted(p.relative_to(a) for p in a.rglob("*") if p.is_file())
        fc = sorted(p.relative_to(c) for p in c.rglob("*") if p.is_file())
        self.assertEqual(fa, fc)
        for rel in fa:
            self.assertEqual((a / rel).read_bytes(), (c / rel).read_bytes(), rel)

    def test_missing_content_gets_placeholder(self):
        (self.skill / "site/content/home.md").unlink()
        b.build(self.skill, self.tmp / "o")
        self.assertIn("has not been written yet", (self.tmp / "o/index.html").read_text(encoding="utf-8"))

    def test_nojekyll_and_pages(self):
        b.build(self.skill, self.tmp / "o")
        o = self.tmp / "o"
        self.assertTrue((o / ".nojekyll").exists())
        for n in ["index.html", "settings.html", "settings-mockup.html", "skill.html",
                  "use-with-your-agent.html", "style.css"]:
            self.assertTrue((o / n).exists(), n)
        self.assertEqual(len(list((o / "elements").glob("*.html"))), 15)

    def test_permission_examples_and_reset_scope(self):
        out = self.tmp / "o"
        b.build(self.skill, out)
        for path in (self.skill / b.MOCKUP_REL, out / "settings-mockup.html"):
            mockup = path.read_text(encoding="utf-8")
            rows = re.findall(r"\{k:'permissions\.[^}]+\}", mockup)
            self.assertEqual(len(rows), 4)
            for row in rows:
                self.assertIn("t:'permission'", row)
                self.assertNotIn("t:'toggle'", row)
            self.assertIn("you must approve each change", mockup)
        home = (out / "index.html").read_text(encoding="utf-8")
        history = (out / "settings-history.html").read_text(encoding="utf-8")
        self.assertIn("reset ordinary settings to their defaults", home)
        self.assertIn("Reset restores an ordinary setting to its default", history)
        self.assertIn("Undo restores the value it had just before the change", history)

    def test_settings_history_page_and_images(self):
        out = self.tmp / "o"
        b.build(self.skill, out)
        page = out / "settings-history.html"
        self.assertTrue(page.exists())
        imgs = re.findall(r'<img src="([^"]+)"', page.read_text(encoding="utf-8"))
        source = self.skill / "site/content/settings-history.md"
        paths = re.findall(r"!\[[^\]]*\]\(([^)]+)\)", source.read_text(encoding="utf-8"))
        self.assertEqual(len(paths), 4)
        self.assertEqual(imgs, ["images/" + Path(p).name for p in paths])
        for path, image in zip(paths, imgs):
            original = (source.parent / path).resolve()
            self.assertEqual(original.parent, self.skill / "design/2026-10-19-settings-locked/screenshots")
            self.assertEqual(original.read_bytes(), (out / image).read_bytes())
        self.assertIn("settings-history.html", (out / "settings.html").read_text(encoding="utf-8"))
        self.assertIn("settings-history.html", (out / "index.html").read_text(encoding="utf-8"))

    def test_every_img_resolves_inside_docs(self):
        out = self.tmp / "o"
        b.build(self.skill, out)
        root = out.resolve()
        for p in out.rglob("*.html"):
            for src in re.findall(r'<img[^>]*\ssrc="([^"]+)"', p.read_text(encoding="utf-8")):
                target = (p.parent / src).resolve()
                self.assertTrue(target.is_file(), "%s -> %s" % (p, src))
                self.assertTrue(root in target.parents, "%s -> %s" % (p, src))


if __name__ == "__main__":
    unittest.main()
