"""Structural invariants for the Familiar repo.

Cheap checks for the class of mistake that has actually shipped: a stage added
without a command, a prompt referenced but never written, a knowledge file named
in a prompt that does not exist. No model, no network, no key. Under a second.
"""
import json
import os
import re
import shutil
import subprocess
import tempfile
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROMPTS = ROOT / "prompts"
ADAPTERS = ROOT / ".claude" / "commands"

# The three ways in. Only harvest is a prompt; board and new-piece are
# script-backed. Every other stage is agent-routed.
PROMPTS_WITH_COMMANDS = {"harvest", "reflect"}
# A command backed by a script instead of a prompt.
COMMANDS_WITHOUT_A_PROMPT = {"board", "doctor", "new-piece"}


def stems(directory):
    return {p.stem for p in directory.glob("*.md")}


# Directories under the repo root that are not the repo's own content.
#
# `.claude/worktrees/` is the one that bites. An agent working in a git
# worktree gets a full checkout of this repo nested inside it, at whatever
# commit that branch is on. A scan that walks the root then reads those files
# as if they were ours, so a branch that is not merged yet, or one that has
# moved on, fails the suite on main. The work is fine and the test is wrong.
#
# `.claude/commands/` IS ours, so this excludes the worktrees path rather than
# the whole of `.claude`.
NOT_REPO_CONTENT = (".git", "pieces", Path(".claude") / "worktrees")


def repo_markdown(root=None):
    """Every markdown file that is this repo's own content.

    Skips nested checkouts and the writer's pieces. Used by any check that
    scans from the root rather than from a named directory.
    """
    root = Path(root) if root is not None else ROOT
    out = []
    for f in sorted(root.rglob("*.md")):
        rel = f.relative_to(root)
        if any(rel == skip or rel.is_relative_to(skip) for skip in
               (Path(s) for s in NOT_REPO_CONTENT)):
            continue
        out.append(f)
    return out


def shipped_prose():
    """Prose that ships as the product.

    docs/ is excluded on purpose: those are working design notes, not the
    tool's own voice. knowledge/private/ and knowledge/proposals/ are excluded
    because neither ships: the first is the writer's own material, kept out of
    git, and the second is what learn proposes before anyone has accepted it.
    Holding either to the house style would mean a writer's private notes
    could fail this repo's tests.
    """
    files = [ROOT / n for n in ("README.md", "CONTRIBUTING.md", "AGENTS.md")]
    for d in ("prompts", "knowledge", "skills", "dex"):
        files += sorted((ROOT / d).rglob("*.md"))
    unshipped = (ROOT / "knowledge" / "private", ROOT / "knowledge" / "proposals")
    return [
        f for f in files
        if f.exists() and not any(f.is_relative_to(u) for u in unshipped)
    ]


class Structure(unittest.TestCase):
    def test_every_command_has_a_prompt(self):
        missing = sorted(stems(ADAPTERS) - stems(PROMPTS) - COMMANDS_WITHOUT_A_PROMPT)
        self.assertEqual([], missing, f"commands with no prompt: {missing}")

    def test_every_prompt_has_a_command(self):
        """Only harvest is a prompt with a slash command; the rest are routed."""
        missing = sorted(PROMPTS_WITH_COMMANDS - stems(ADAPTERS))
        self.assertEqual([], missing, f"slash commands with no adapter: {missing}")

    def test_setup_installs_every_adapter(self):
        """setup.sh installs the three ways in: board, new-piece, harvest."""
        setup = (ROOT / "scripts" / "setup.sh").read_text()
        for cmd in ("board", "new-piece", "harvest"):
            self.assertIn(cmd, setup, f"setup.sh missing {cmd} command")

    def test_setup_takes_out_commands_that_no_longer_exist(self):
        """Installing must remove an earlier version's commands, not just add.

        The installer only ever wrote files, so a writer upgrading kept every
        command from the version before. A left-behind command is worse than a
        missing one: it still appears in the agent's list and calls a prompt
        that is not there any more. It must not reach past its own files, so
        the writer's own commands survive an install.
        """
        setup = (ROOT / "scripts" / "setup.sh").read_text()
        self.assertIn("rm -f", setup,
                      "setup.sh never removes a command, so an upgrade leaves "
                      "the previous version's commands installed.")
        self.assertIn('for f in "$dir"/familiar-*.md', setup,
                      "setup.sh no longer scopes its cleanup to familiar-*.md, "
                      "so it may delete a command the writer wrote.")
        self.assertNotIn('rm -f "$dir/reflect.md"', setup,
                         "setup.sh deletes the /reflect alias, which has a "
                         "scheduled nudge pointing at it.")

    def test_the_reflect_alias_is_installed(self):
        """A scheduled nudge tells the writer to reflect, so /reflect must exist.

        reflect is not a way into a piece, so it is not one of the three
        commands, but reflection-nudge.sh points at it on a cadence. A nudge
        naming a command the writer does not have is worse than no nudge.
        """
        setup = (ROOT / "scripts" / "setup.sh").read_text()
        self.assertIn('ALIAS="reflect"', setup,
                      "setup.sh no longer installs the /reflect alias.")
        self.assertTrue((ADAPTERS / "reflect.md").is_file(),
                        "the reflect adapter is missing.")

    def test_the_dex_installer_seeds_every_knowledge_file(self):
        """It must glob knowledge/, never enumerate it.

        Same shape of mistake as the hardcoded adapter list, with a quieter
        failure: a knowledge file missing from the vault means the stage that
        needs it reads the shipped template instead of the writer's house, and
        nothing errors. The output looks like a bad edit rather than a missing
        file, so it gets argued with instead of investigated.
        """
        install = (ROOT / "dex" / "install.sh").read_text()
        self.assertNotIn("for f in positioning.md", install,
                         "dex/install.sh enumerates the knowledge files again, "
                         "so anything added later will not reach a vault.")
        self.assertIn('find . -name "*.md"', install,
                      "dex/install.sh no longer globs knowledge/.")

    def test_adapters_carry_the_home_placeholder(self):
        bad = [p.name for p in ADAPTERS.glob("*.md")
               if "{{FAMILIAR_HOME}}" not in p.read_text()]
        self.assertEqual([], bad, f"adapters missing the home placeholder: {bad}")

    def test_referenced_prompts_exist(self):
        missing = set()
        for f in repo_markdown():
            for ref in re.findall(r"prompts/([a-z0-9-]+)\.md", f.read_text()):
                if not (PROMPTS / f"{ref}.md").exists():
                    missing.add(f"{ref}.md in {f.relative_to(ROOT)}")
        self.assertEqual(set(), missing, f"dangling prompt references: {sorted(missing)}")

    def test_a_nested_checkout_is_not_repo_content(self):
        """A worktree under .claude/ is a checkout of this repo at another
        commit. Reading its files as ours means an unmerged branch can fail
        main's suite, which happened on 25 September 2026: a held PR's
        draft.md referenced a prompt that did not exist on main yet.

        .claude/commands/ is ours and must survive the same filter.
        """
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "prompts").mkdir()
            (root / "prompts" / "real.md").write_text("see prompts/real.md")
            (root / ".claude" / "commands").mkdir(parents=True)
            (root / ".claude" / "commands" / "ours.md").write_text("ours")
            (root / ".claude" / "worktrees" / "agent-x" / "prompts").mkdir(parents=True)
            (root / ".claude" / "worktrees" / "agent-x" / "prompts" / "draft.md").write_text(
                "see prompts/not-on-main.md")
            (root / "pieces" / "2026-01-01-x").mkdir(parents=True)
            (root / "pieces" / "2026-01-01-x" / "draft.md").write_text("the writer's own")

            found = {f.relative_to(root).as_posix() for f in repo_markdown(root)}

        self.assertIn("prompts/real.md", found)
        self.assertIn(".claude/commands/ours.md", found, "commands/ is repo content")
        self.assertNotIn(".claude/worktrees/agent-x/prompts/draft.md", found,
                         "a nested checkout is not this repo's content")
        self.assertNotIn("pieces/2026-01-01-x/draft.md", found,
                         "the writer's pieces are not repo content")

    def test_referenced_knowledge_files_exist(self):
        missing = set()
        searched = list(PROMPTS.glob("*.md"))
        searched += list((ROOT / "skills").rglob("*.md"))
        searched += list((ROOT / "dex").rglob("*.md"))
        searched += [ROOT / "AGENTS.md"]
        for f in searched:
            for ref in re.findall(r"knowledge/([a-z0-9_/-]+\.md)", f.read_text()):
                if not (ROOT / "knowledge" / ref).exists():
                    missing.add(f"{ref} in {f.relative_to(ROOT)}")
        self.assertEqual(set(), missing, f"dangling knowledge references: {sorted(missing)}")

    def test_referenced_scripts_exist(self):
        missing = set()
        for f in list(PROMPTS.glob("*.md")) + list((ROOT / "skills").rglob("*.md")):
            for ref in re.findall(r"scripts/([a-z0-9_.-]+)", f.read_text()):
                if not (ROOT / "scripts" / ref).exists():
                    missing.add(f"{ref} in {f.relative_to(ROOT)}")
        self.assertEqual(set(), missing, f"dangling script references: {sorted(missing)}")

    def test_the_skill_lists_every_stage(self):
        """The skill's table is how a stage is discovered. A stage missing from
        it exists but is invisible."""
        skill = (ROOT / "skills" / "familiar" / "SKILL.md").read_text()
        listed = set(re.findall(r"`prompts/([a-z0-9-]+)\.md`", skill))
        # Prompts that are not stages: a block the writer pastes, not a route.
        not_stages = {"log"}
        prompts = {p.stem for p in PROMPTS.glob("*.md")}
        self.assertEqual(set(), prompts - listed - not_stages,
                         "prompts with no row in the skill's stage table")
        self.assertEqual(set(), listed - prompts, "skill rows naming a prompt that does not exist")
        self.assertEqual(set(), not_stages - prompts, "a not-a-stage exception for a prompt that is gone")

    def test_the_site_lists_every_stage(self):
        """familiar.intentionaut.com lists the three ways in."""
        site = ROOT / "site" / "index.html"
        if not site.is_file():
            self.skipTest("no site/ in this checkout")
        text = site.read_text()
        for cmd in ("board", "new-piece", "harvest"):
            self.assertIn(cmd, text, f"site missing slash command: {cmd}")

    def test_the_share_card_says_what_the_page_says(self):
        """A pasted link is read in a feed, so it carries the hook, not the
        search title.

        The two are allowed to differ and do so on purpose. What they may not
        do is drift: og:title and twitter:title must match the h1, so someone
        arriving from a shared link lands on the line they clicked. <title>
        keeps the category words and is deliberately not checked against them.
        """
        site = ROOT / "site" / "index.html"
        if not site.is_file():
            self.skipTest("no site/ in this checkout")
        text = site.read_text()

        h1 = re.search(r"<h1>(.*?)</h1>", text, re.S)
        self.assertIsNotNone(h1, "the front page has no h1")
        heading = re.sub(r"<[^>]+>", "", h1.group(1)).strip()

        for prop in ('property="og:title"', 'name="twitter:title"'):
            m = re.search(prop + r' content="([^"]*)"', text)
            self.assertIsNotNone(m, f"{prop} is missing")
            self.assertEqual(heading, m.group(1),
                             f"{prop} no longer matches the h1. Either the "
                             f"heading changed without the share card, or the "
                             f"two were merged back together.")

    def test_the_release_notes_page_matches_the_changelog(self):
        """The site is canonical for the product, so it cannot lag the source.

        releases.html is generated from CHANGELOG.md. It is committed so the
        site keeps its promise of needing no build step, which means it can be
        committed stale. Comparing against a fresh render is what stops that.

        `--check` rather than a rebuild, because the rebuild repaired the file
        as a side effect of testing it: the first run went red and wrote the
        fix, every run after went green, and the stale page could still be the
        one in the commit. A check that heals what it finds can only fail once.
        """
        page = ROOT / "site" / "releases.html"
        if not (ROOT / "site").is_dir():
            self.skipTest("no site/ in this checkout")
        before = page.read_text() if page.is_file() else None
        r = subprocess.run([sys.executable, str(ROOT / "scripts" / "build-site.py"), "--check"],
                           capture_output=True, text=True)
        self.assertEqual(0, r.returncode, r.stderr.strip())
        self.assertEqual(before, page.read_text() if page.is_file() else None,
                         "--check wrote to the page it was checking")

    def test_no_prompt_fixes_anything_silently(self):
        """Every edit surfaces a decision; the writer accepts or rejects it.

        The social stage once told an agent to fix mechanical violations
        silently, which made a self-graded one-word field the only quality
        check a post ever got. This is that regression, written broadly enough
        to catch the next prompt that reaches for the same shortcut.
        """
        pattern = re.compile(r"(fix|correct|appl|chang|rewrit)\w*[^.]{0,60}?"
                             r"(silently|quietly|without (?:asking|telling))",
                             re.IGNORECASE)
        offenders = []
        for path in PROMPTS.glob("*.md"):
            # Whole file, whitespace collapsed: the wording this guards against
            # was wrapped across two lines, so a line-by-line search misses it.
            text = " ".join(path.read_text().split())
            found = pattern.search(text)
            if found:
                offenders.append(f"{path.name}: {found.group(0)!r}")
        self.assertEqual([], offenders, f"prompts fixing things silently: {offenders}")

    def test_the_social_gate_runs_the_edit_stage(self):
        """Gate 2 of `social` is where a picked post gets its edit pass.

        Posts shipped for a while with no edit stage at all: `dev-edit` and
        `line-edit` cover a piece, and nothing covered a post. The quality pass
        was previously a separate social-edit stage; it is now inlined into
        social.md at gate 2.
        """
        social = (PROMPTS / "social.md").read_text()
        # Gate 2 must contain the quality pass logic (was in social-edit)
        self.assertIn("social-rules.md", social,
                       "social stage no longer reads social-rules.md at gate 2")
        self.assertIn("style-rules.md", social,
                       "social stage no longer reads style-rules.md at gate 2")
        self.assertIn("viewpoint", social.lower(),
                       "social stage no longer offers viewpoints for failed posts")
        self.assertIn("two questions", social.lower(),
                       "social stage no longer asks the two questions after the pick")

    def test_plugin_commands_up_to_date(self):
        """commands/ is generated from .claude/commands/ by build-plugin.py.

        It is committed so the plugin needs no build step, which means it can
        be committed stale. Two sets of the same commands drifting apart is
        the failure this catches: the adapter gets a fix and the plugin keeps
        shipping the old wording.
        """
        out = ROOT / "commands"
        self.assertTrue(out.is_dir(),
                        "commands/ is missing. Run scripts/build-plugin.py")
        result = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "build-plugin.py"), "--check"],
            capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)

    def test_plugin_commands_carry_no_unresolved_placeholders(self):
        """A shipped command must not still say {{FAMILIAR_HOME}}.

        setup.sh substitutes those at install time. A plugin has no install
        step, so anything left behind reaches the writer as literal braces.
        """
        offenders = []
        for path in (ROOT / "commands").glob("*.md"):
            if "{{" in path.read_text():
                offenders.append(path.name)
        self.assertEqual([], offenders,
                         f"unsubstituted placeholders in commands/: {offenders}")

    def test_plugin_manifests_name_the_same_plugin(self):
        """The marketplace entry and the plugin manifest have to agree.

        They are two files a person edits by hand, and a mismatch fails at
        install time with a message about a plugin nobody has heard of.
        """
        manifest = json.loads((ROOT / ".claude-plugin" / "plugin.json").read_text())
        market = json.loads((ROOT / ".claude-plugin" / "marketplace.json").read_text())
        names = [p["name"] for p in market["plugins"]]
        self.assertIn(manifest["name"], names,
                      f"plugin.json is '{manifest['name']}', marketplace lists {names}")
        for plugin in market["plugins"]:
            self.assertIn("source", plugin, f"{plugin['name']} has no source")

    WRITING_STAGES = ("draft", "dev-edit", "line-edit")
    SEARCH_MARKERS = ("themes.md", "target quer", "already ranks for", "## search")

    def test_writing_stages_never_read_themes_or_search(self):
        """No query reaches a sentence.

        themes.md carries a Search section for finalise. The stages that write
        or edit prose must not know it exists, or the writing starts bending
        toward what ranks. Cheap to hold, and the only thing keeping this from
        becoming an SEO tool.
        """
        offenders = []
        for stem in self.WRITING_STAGES:
            text = (PROMPTS / f"{stem}.md").read_text().lower()
            for marker in self.SEARCH_MARKERS:
                if marker in text:
                    offenders.append(f"{stem}.md mentions {marker!r}")
        self.assertEqual([], offenders, f"writing stages touching search: {offenders}")

    def test_themes_template_keeps_search_quarantined(self):
        """The theme block carries no query field; those live under ## Search."""
        text = (ROOT / "knowledge" / "themes.md").read_text()
        self.assertIn("\n## Search\n", text)
        body, _, search = text.partition("\n## Search\n")
        for field in ("Target queries", "Already ranks for"):
            self.assertNotIn(field, body, f"{field} sits in the theme block, not under ## Search")
            self.assertIn(field, search)
        self.assertIn("Written for:", body)
        self.assertNotIn("Serves:", body)

    def test_reflection_questions_open_with_a_w_and_carry_no_verdict(self):
        """Every question in the shipped bank opens with who, what, when, where
        or why, sits under one of exactly those five headings, and contains none
        of the words that turn a question into a review."""
        text = (ROOT / "knowledge" / "reflection.md").read_text()
        bank = text.partition("## The questions\n")[2]
        heads = re.findall(r"^### (.+)$", bank, re.M)
        self.assertEqual(heads, ["Who", "What", "When", "Where", "Why"])
        questions = [l[2:] for l in bank.splitlines() if l.startswith("- ")]
        self.assertGreaterEqual(len(questions), 25)
        verdicts = ("avoid", "pretend", "regret", "wrong", "waste", "should",
                    " just ", "polish", "any right to", "actually")
        for q in questions:
            self.assertRegex(q, r"^(Who|What|When|Where|Why)\b", q)
            self.assertTrue(q.endswith("?"), q)
            for v in verdicts:
                self.assertNotIn(v, q.lower(), f"{v!r} in {q!r}")
        prompt = (ROOT / "prompts" / "reflect.md").read_text()
        self.assertIn("## Tone", prompt)
        self.assertIn("two different sections", prompt)

    def test_setup_reports_and_hands_back(self):
        """The installer says what it installed; the welcome is said once, by
        the CLI, so it must not also live here."""
        setup = (ROOT / "scripts" / "setup.sh").read_text()
        self.assertNotIn("watching you work", setup)
        self.assertNotIn("Three ways in", setup)
        self.assertIn("--no-doctor", setup)

    def test_positioning_gates_the_draft_not_the_start(self):
        out = subprocess.run([sys.executable, str(ROOT / "scripts" / "doctor.py"), "--config", str(ROOT / "knowledge")],
                             capture_output=True, text=True).stdout
        self.assertIn("needed before a draft", out)
        self.assertNotIn("needed to start", out)
        self.assertIn("run:  familiar", out)
        text = (ROOT / "knowledge" / "positioning.md").read_text()
        later = text.index("## Later, if you keep themes")
        # Segments moved up under Audience on 2026-09-10, when harvest started
        # organising ready topics by them. A section a stage reads every run is
        # not "later", and the writer meets it next to the one reader it grows
        # out of. The business-development cap stays below: nothing reads it
        # until a theme declares that job.
        audience = text.index("## Audience")
        self.assertGreater(text.index("### Segments"), audience)
        self.assertLess(text.index("### Segments"), text.index("## Voice in brief"))
        self.assertGreater(text.index("### How often business development may run"), later)
        self.assertLess(text.index("## Voice in brief"), later)

    def test_observations_carry_a_contrast_and_skip_filler(self):
        """A count on its own is not an observation. A repo that commits every
        day with reasons on half its messages yields no cadence line and no
        reasoning-ratio line; a revert of something added yields a lifetime."""
        import importlib.util
        spec = importlib.util.spec_from_file_location("pd", ROOT / "scripts" / "project-digest.py")
        pd = importlib.util.module_from_spec(spec); spec.loader.exec_module(pd)
        with tempfile.TemporaryDirectory() as tmp:
            g = lambda *a, **k: subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t", *a], cwd=tmp,
                                               capture_output=True, text=True, check=True, env={**os.environ, **k})
            g("init", "-q")
            plan = [("2026-07-01", "start", ""), ("2026-07-02", "add tagging", "people asked"),
                    ("2026-07-03", "tweak colours", ""), ("2026-07-16", "revert tagging", "four tags in two weeks")]
            for i, (d, subj, body) in enumerate(plan):
                Path(tmp, f"f{i}").write_text("x"); g("add", ".")
                g("commit", "-q", "-m", subj, *(["-m", body] if body else []),
                  GIT_AUTHOR_DATE=f"{d}T10:00:00", GIT_COMMITTER_DATE=f"{d}T10:00:00")
            obs = pd.observations(pd.history(tmp))
            texts = [o[0] for o in obs]
            self.assertTrue(any("was undone 14 days later" in x for x in texts), texts)
            self.assertFalse(any("say why, not only what" in x for x in texts), "2 of 4 is even, not a contrast")
            self.assertLessEqual(len(obs), 5)
            for text, ev, score in obs:
                self.assertTrue(ev, f"no evidence on {text!r}")
                self.assertTrue(0 < score <= 1, (text, score))
            digest = pd.digest_repo(tmp)[1]
            self.assertIn("## Observations", digest)
            self.assertLess(digest.index("## Observations"), digest.index("## The days that stand out"))

    def test_the_reader_is_offered_first_and_only_when_missing(self):
        """The one rung that needs no history, and the guard against nagging.

        Both directions, because a check that fires on a writer who has already
        answered is worse than no check: it is the offer they learn to skip.
        The reader is a section, not a file, so a complete positioning.md with
        the shipped `[your reader]` still counts as unsaid.
        """
        sys.path.insert(0, str(ROOT / "scripts"))
        import context
        shipped = (ROOT / "knowledge" / "positioning.md").read_text()
        with tempfile.TemporaryDirectory() as kn:
            kn = Path(kn)

            (kn / "positioning.md").write_text(shipped)
            c = context.context_counts(kn)
            self.assertEqual("template", c["reader"])
            offers = context.gathering_offers(c, "a")
            self.assertIn("who you write for", offers[0],
                          "the rung needing no history is offered first")
            self.assertIn("Reader               not said yet",
                          "\n".join(context.context_lines(c)))

            said = shipped.replace("[your reader]",
                                   "A product lead who has read the pitch already.")
            (kn / "positioning.md").write_text(said)
            c = context.context_counts(kn)
            self.assertEqual("declared", c["reader"])
            self.assertNotIn("who you write for", "\n".join(context.gathering_offers(c, "a")),
                             "answered once is never asked again")

            # Segments are counted wherever the writer put them under Audience,
            # by the id in backticks, and the shipped `id` example is not one.
            self.assertEqual(0, context.segment_count(kn))
            (kn / "positioning.md").write_text(said.replace(
                "## Voice in brief",
                "- `buyers`: who they are. Wants: proof. Win: a call.\n"
                "- `referrers`: who they are. Wants: one line. Win: a forward.\n\n"
                "## Voice in brief", 1))
            self.assertEqual(2, context.segment_count(kn))

    def test_context_is_counted_not_felt(self):
        """The context block counts digests, registered logs, reflection entries
        and ingested writing from the filesystem, and offers only what is
        missing."""
        sys.path.insert(0, str(ROOT / "scripts"))
        import context
        with tempfile.TemporaryDirectory() as kn, tempfile.TemporaryDirectory() as refl:
            kn = Path(kn)
            shutil.copy(ROOT / "knowledge" / "voice-guide.md", kn / "voice-guide.md")
            (kn / "digests").mkdir(); (kn / "digests" / "a.md").write_text("# a\n")
            (kn / "build-logs.md").write_text("- Projects live in: ~/Projects\n\n## Watched\n\n- `~/Projects/a`: `A-LOG.md`\n")
            (kn / "reflection.md").write_text(f"- Reflection: on\n- Reflections live in: {refl}\n")
            Path(refl, "a.md").write_text("## 2026-09-01\n\nx\n\n## 2026-09-04\n\ny\n")
            c = context.context_counts(kn)
            self.assertEqual((1, 1, 2, False), (c["projects"], c["logs"], c["reflections"], c["past_writing"]))
            offers = "\n".join(context.gathering_offers(c, "a"))
            self.assertIn("engage --all", offers)
            self.assertNotIn("log add", offers, "a log is already registered")
            self.assertIn("learn ingest", offers)
            self.assertNotIn("reflection.md", offers, "reflection is already on")
            self.assertTrue(context.enough_for_themes(c))
            lines = "\n".join(context.context_lines(c))
            self.assertIn("Reflections          2 entries", lines)
        out = subprocess.run([sys.executable, str(ROOT / "scripts" / "doctor.py"), "--config", str(ROOT / "knowledge")],
                             capture_output=True, text=True).stdout
        self.assertIn("What I have to work from:", out)

    def test_first_engagement_never_ends_on_a_story_gate(self):
        skill = (ROOT / "skills" / "familiar" / "SKILL.md").read_text()
        step3 = skill[skill.index("3. **Nothing exists yet.**"):skill.index("4. **Several pieces in flight.**")]
        self.assertIn("Observations", step3)
        self.assertIn("what there is to work from", step3)
        self.assertIn("Do\n      not ask \"which of these is worth telling?\"", step3)
        cli = (ROOT / "scripts" / "familiar").read_text()
        self.assertNotIn("Which of these is worth telling", cli)

    def test_doctor_reads_the_template_as_unset(self):
        """The shipped reflection.md says "[on / off]"; that is neither."""
        out = subprocess.run([sys.executable, str(ROOT / "scripts" / "doctor.py"), "--config", str(ROOT / "knowledge")],
                             capture_output=True, text=True).stdout
        self.assertIn("Reflection: template", out)
        self.assertNotIn("Reflection: on", out)

    def _doctor(self, home, url):
        env = {**os.environ, "HOME": home, "FAMILIAR_UPDATE_URL": url, "FAMILIAR_KNOWLEDGE": str(ROOT / "knowledge")}
        return subprocess.run([sys.executable, str(ROOT / "scripts" / "doctor.py")],
                              capture_output=True, text=True, env=env).stdout

    def test_update_check_is_off_by_default(self):
        """The shipped updates.md is the template, and the template is off."""
        with tempfile.TemporaryDirectory() as home:
            out = self._doctor(home, "file:///nonexistent")
            self.assertNotIn("Update:", out)
            self.assertFalse((Path(home) / ".familiar" / "update-check").exists())

    def test_update_check_reads_a_page_says_unknown_and_caches_for_the_day(self):
        with tempfile.TemporaryDirectory() as home, tempfile.TemporaryDirectory() as kn:
            for name in ("positioning.md", "voice-guide.md"):
                shutil.copy(ROOT / "knowledge" / name, Path(kn) / name)
            (Path(kn) / "updates.md").write_text("- Update check: on\n")
            page = Path(home) / "releases.html"
            page.write_text('<h2 id="v9-9-9">9.9.9</h2>')
            env = {**os.environ, "HOME": home, "FAMILIAR_UPDATE_URL": page.as_uri(), "FAMILIAR_KNOWLEDGE": kn}
            run = lambda: subprocess.run([sys.executable, str(ROOT / "scripts" / "doctor.py")], capture_output=True, text=True, env=env).stdout
            self.assertIn("Update: 9.9.9 is out", run())
            stamp = Path(home) / ".familiar" / "update-check"
            self.assertTrue(stamp.is_file())
            # Same day: the cached answer is reprinted and the page is not read again.
            page.unlink()
            self.assertIn("Update: 9.9.9 is out", run())
            # A stale stamp with an unreachable page says unknown, never current,
            # and the failure is not written back as the day's answer.
            stamp.write_text("2000-01-01 9.9.9\n")
            self.assertIn("Update: unknown", run())
            self.assertEqual("2000-01-01 9.9.9", stamp.read_text().strip())

    def _doctor_module(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location("doctor_under_test", ROOT / "scripts" / "doctor.py")
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        return mod

    def _house(self, kn):
        for name in ("positioning.md", "voice-guide.md"):
            shutil.copy(ROOT / "knowledge" / name, Path(kn) / name)

    def _run_doctor_main(self, mod, kn):
        import contextlib
        import io
        from unittest import mock
        buf = io.StringIO()
        env = {k: v for k, v in os.environ.items() if k not in ("FAMILIAR_PIECES", "FAMILIAR_CONFIG")}
        with mock.patch.dict(os.environ, env, clear=True), \
             mock.patch.object(sys, "argv", ["doctor.py", "--config", kn]), \
             contextlib.redirect_stdout(buf):
            code = mod.main()
        return code, buf.getvalue()

    def test_update_unknown_blames_the_clone_when_its_version_is_missing(self):
        import contextlib
        import io
        from unittest import mock
        mod = self._doctor_module()
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / "updates.md").write_text("- Update check: on\n")
            page = Path(tmp) / "releases.html"
            page.write_text('<h2 id="v9-9-9">9.9.9</h2>')
            buf = io.StringIO()
            with mock.patch.object(mod, "local_version", return_value=None), \
                 mock.patch.object(mod, "RELEASES_URL", page.as_uri()), \
                 mock.patch.object(mod, "UPDATE_STAMP", Path(tmp) / "stamp"), \
                 contextlib.redirect_stdout(buf):
                mod.check_update(Path(tmp))
        out = buf.getvalue()
        self.assertIn("Update: unknown (could not read this clone's version)", out)
        self.assertNotIn("release page", out)

    def test_local_version_is_none_for_a_plugin_json_that_is_not_json(self):
        from unittest import mock
        mod = self._doctor_module()
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / ".claude-plugin").mkdir()
            (Path(tmp) / ".claude-plugin" / "plugin.json").write_text("{nope")
            with mock.patch.object(mod, "HOME", Path(tmp)):
                self.assertIsNone(mod.local_version())

    def test_a_failing_context_block_is_reported_as_skipped(self):
        from unittest import mock
        mod = self._doctor_module()
        with tempfile.TemporaryDirectory() as kn:
            self._house(kn)
            with mock.patch("context.context_counts", side_effect=RuntimeError("digests folder is locked")):
                code, out = self._run_doctor_main(mod, kn)
        self.assertEqual(0, code)
        self.assertIn("What I have to work from: skipped: RuntimeError: digests folder is locked", out)
        self.assertNotIn("Traceback", out)

    def test_a_failing_channels_block_is_reported_as_skipped(self):
        from unittest import mock
        mod = self._doctor_module()
        with tempfile.TemporaryDirectory() as kn:
            self._house(kn)
            with mock.patch("channel_check.parse_registry", return_value={"a": {}}), \
                 mock.patch("channel_check.check", side_effect=ValueError("channels.md is unreadable")):
                code, out = self._run_doctor_main(mod, kn)
        self.assertEqual(0, code)
        self.assertIn("Channels: skipped: ValueError: channels.md is unreadable", out)
        self.assertNotIn("Traceback", out)

    def test_nothing_asks_the_writer_which_stage(self):
        """A writer should never be asked to name a stage or a mode.

        Familiar records where every piece is and can read it. The one
        question it may ask is about the writer's material or which piece.
        """
        offenders = []
        for path in list(PROMPTS.glob("*.md")) + list((ROOT / "skills").rglob("*.md")) + list((ROOT / "dex").rglob("*.md")):
            text = path.read_text().lower()
            for phrase in ("ask which stage", "ask which mode", "ask which one", "which stage are you", "what stage are you"):
                if phrase in text:
                    offenders.append(f"{path.relative_to(ROOT)}: {phrase!r}")
        self.assertEqual([], offenders, f"asks the writer to name a stage: {offenders}")

    def test_project_digest_reads_a_history(self):
        """Three commits in, three commits out, with the sections a brief needs."""
        with tempfile.TemporaryDirectory() as tmp:
            g = lambda *a: subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t", *a], cwd=tmp, capture_output=True, text=True, check=True)
            g("init", "-q")
            for i, (subj, body) in enumerate([("start", ""), ("add the thing", "Because the other way was wrong."), ("fix: it broke", "")]):
                Path(tmp, f"f{i}").write_text("x")
                g("add", ".")
                g("commit", "-q", "-m", subj, *(["-m", body] if body else []))
            out = subprocess.run([sys.executable, str(ROOT / "scripts" / "project-digest.py"), tmp], capture_output=True, text=True)
            self.assertEqual(0, out.returncode, out.stderr)
            self.assertIn("3 commits", out.stdout)
            for section in ("## The days that stand out", "## Where the work went", "## Commits that carried reasoning", "## Corrections the messages admit to", "## The history, by day"):
                self.assertIn(section, out.stdout)
            self.assertIn("Because the other way was wrong.", out.stdout)
            self.assertIn("fix: it broke", out.stdout.split("## Corrections the messages admit to")[1])

    def test_project_digest_all_writes_one_file_per_repo(self):
        with tempfile.TemporaryDirectory() as root:
            for name in ("alpha", "beta"):
                d = Path(root, name); d.mkdir()
                subprocess.run(["git", "init", "-q"], cwd=d, check=True)
                Path(d, "f").write_text("x")
                subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t", "add", "."], cwd=d, check=True)
                subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "-m", f"first {name}"], cwd=d, check=True)
            Path(root, "notarepo").mkdir()
            out_dir = Path(root, "out")
            res = subprocess.run([sys.executable, str(ROOT / "scripts" / "project-digest.py"), "--all", root, str(out_dir)], capture_output=True, text=True)
            self.assertEqual(0, res.returncode, res.stderr)
            self.assertEqual({"alpha.md", "beta.md"}, {p.name for p in out_dir.iterdir()})
            self.assertIn("2 projects", res.stdout)

    def test_no_em_dashes_in_shipped_prose(self):
        """Familiar's own first style rule bans them, so its prose must obey.

        style-rules.md is exempt on the one line that states the rule and has
        to name the character to do so.
        """
        offenders = []
        for path in shipped_prose():
            rel = str(path.relative_to(ROOT))
            for i, line in enumerate(path.read_text().splitlines(), 1):
                if "—" in line or "―" in line:
                    if rel == "knowledge/style-rules.md" and "No em dashes" in line:
                        continue
                    offenders.append(f"{rel}:{i}")
        self.assertEqual([], offenders, f"em dashes in shipped prose: {offenders}")


class RoughDraftStage(unittest.TestCase):
    """prompts/rough-draft.md is prompt-only, like interview or case-study:
    no script backs it, so its own correctness is asserted on the prose."""

    def setUp(self):
        self.prompt = (PROMPTS / "rough-draft.md").read_text()
        self.draft = (PROMPTS / "draft.md").read_text()

    def test_the_four_things_this_pass_does_are_present(self):
        rules = [
            "Reorder and group the material into the argument's natural order",
            "Cut tangents and circles",
            "the spark goes first",
            "Move her sentences, never rewrite them",
        ]
        for rule in rules:
            self.assertIn(rule, self.prompt, f"missing rule: {rule!r}")

    def test_the_three_exclusions_are_present(self):
        exclusions = [
            "All sentence-level work",
            "New content: nothing invented",
            "Polish of any kind",
        ]
        for exclusion in exclusions:
            self.assertIn(exclusion, self.prompt, f"missing exclusion: {exclusion!r}")

    def test_the_file_discovery_rule_is_documented(self):
        """The pattern and the newest-by-mtime rule both have to be spelled
        out, or 'the newest raw capture' is not something two runs would
        agree on."""
        self.assertIn("voice-*.md", self.prompt)
        self.assertIn("modification time", self.prompt)
        self.assertIn("newest first", self.prompt)

    def test_it_does_not_apply_voice_or_style_yet(self):
        self.assertIn("do NOT apply them yet", self.prompt)

    def test_cuts_go_to_cuts_md_with_a_flag(self):
        self.assertIn("cuts.md", self.prompt)
        self.assertIn("Flag: reusable", self.prompt)

    def test_knowledge_references_are_relative(self):
        for ref in re.findall(r"knowledge/[a-z0-9_/-]+\.md", self.prompt):
            self.assertTrue((ROOT / ref).exists(), f"dangling reference: {ref}")
        self.assertNotIn("/Users/", self.prompt)
        self.assertNotIn("/Documents/", self.prompt)

    def test_the_bring_gates_third_option_is_in_draft_md(self):
        self.assertIn("**Shape it first.**", self.draft)
        self.assertIn("prompts/rough-draft.md", self.draft)
        self.assertIn("voice-*.md", self.draft)
        # It sits alongside the two existing options, in the same shape.
        shape_it_first = self.draft.index("**Shape it first.**")
        carry_across = self.draft.index("**Carry your words across.**")
        rebuild = self.draft.index("**Rebuild on the chosen spine.**")
        self.assertLess(shape_it_first, carry_across)
        self.assertLess(carry_across, rebuild)
        section = self.draft[shape_it_first:carry_across]
        self.assertIn("`Buys:`", section)
        self.assertIn("`Costs:`", section)

    def test_the_skill_table_lists_rough_draft(self):
        skill = (ROOT / "skills" / "familiar" / "SKILL.md").read_text()
        self.assertIn("`prompts/rough-draft.md`", skill)

    def test_rough_draft_has_a_context_log_close(self):
        self.assertIn("Context log:", self.prompt)
        self.assertIn("knowledge/context-log.md", self.prompt)


if __name__ == "__main__":
    unittest.main()
