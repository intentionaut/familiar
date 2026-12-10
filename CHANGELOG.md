# Changelog

New changes to Familiar. Written for the writer using it, not the developer.

## How these are written

Hard rules. An entry that breaks one of them does not ship.

`docs/public-writing.md` covers every release note and pull request in this
repo. The rules below add to it.

1. **Nothing that reports on a person's working.** No dates from a session, no
   piece titles, no description of how someone wrote or how their run went, no
   detail traceable to one person's setup. A release note is not an incident
   report, and the maintainer's own work is not evidence to publish.

   The test is attributability, not origin. A concrete number that illustrates a
   failure mode is good writing and stays, because a stranger reads it as an
   example. The same number stops being an example the moment it carries a date,
   a name, or a sentence about whose run produced it.
2. **Nothing from a conversation.** What was said while building this is
   private, including when it was the reason for the change.
3. **Never disparage the tool, past or present.** Describe what it does now. A
   change that corrects earlier behaviour says what is better in one clause and
   moves on. No adjectives about how bad the old way was, and no jokes at the
   product's expense.
4. **Benefit first, mechanism second.** The reader is deciding whether to
   update, not reviewing the diff.
5. **Plain words.** If a term would send a non-technical reader to a search
   engine, explain it in the clause or cut it.
6. **Three to five bullets, and fewer is usually better.** A release that seems
   to need more is usually two releases, or one bullet repeated. Each bullet
   carries what the reader gets; the bold lead may name the capability or just
   name the area it is in, whichever gets them to the sentence faster. What a
   bullet may not do is explain why the change was a good idea. The reader is
   deciding whether to update, not reviewing the reasoning.
7. **Write the capability, not the correction.** When a change exists because
   something was wrong, this is the one place that must not show. Name what the
   reader now has. A rule that only removes something is half written until it
   says what fills the space.
8. **No relief from a burden they never carried.** A bullet that names what a
   feature spares the reader ("no report to open", "no extra step", "without
   leaving the terminal") only works when the reader lived through the thing
   being spared. Where they never had it, the sentence is describing a design
   conversation they were not in, and it leaves them wondering what they missed.
   The test is whether the absence was ever present in a version they used. If
   it was not, say where the work happens rather than where it does not.
9. **A quiet release is a real release.** Not everything that ships is news. A
   version whose changes the reader will never notice is written as "Bug fixes
   and updates." and nothing else, and that entry is finished, not lazy.
   Spending five bullets on housekeeping teaches people to skim the ones that
   matter. Where something did move that a reader would want to know about, say
   that one thing in a sentence under the line and leave the rest out.

---

## 0.71.0 (2026-11-06)

- **Build logs keep what a post needs.** Each entry now records who the work was for and what they needed, what the AI got right or wrong, the skills it shows in the terms job listings use, and a question a leader would ask about it, with the answer. Every line rests on something that happened.

## 0.70.0 (2026-11-06)

- **Edits come back as a finished draft.** Dev-edit and line-edit apply their fixes and hand you the revised draft to accept, reject or rewrite in your own words. A question reaches you only when the draft needs something only you know.
- **Your draft is kept before it changes.** Accepting a revised draft saves the current one to the piece's kept versions, checks the copy matches, and only then replaces it. If any step fails, your draft stays as it was.

## 0.69.0 (2026-10-27)

- **Finalise proposes preview text.** Each subject line now comes with the line an inbox shows after it, about 90 characters, saying what the reader gets.

## 0.68.0 (2026-10-25)

- **Record a post that went out on LinkedIn or Bluesky.** `record-sent.py` adds the date, channel and address of a post to the piece's `final.md`, so the piece shows as sent and its link can be used. It shows what it would add first and writes only when you confirm.
- **It leaves your words and earlier records alone.** The text is untouched, a send already recorded is never overwritten, and if the piece does not read back as sent the original is put back.

## 0.67.0 (2026-10-18)

- **Compare your board with what your newsletter actually sent.** `beehiiv-reconcile.py` reads every sent and archived post from your Beehiiv publication and lists, for each card, the live post it looks like and the web address to use. It changes nothing; you accept or reject each row.
- **Each match shows its reason.** An address already on the card comes first, then the same title, then a close one. A close match is only a suggestion, two equal candidates are both listed with none picked, and a card with no live post says so.

## 0.66.0 (2026-10-18)

- **Channel ids are `linkedin` and `bluesky`, and the template declares both.** The LinkedIn feed channel is now `linkedin` (it was `linkedin-feed`), and a new `bluesky` block carries the job, a 300-character limit, inline link placement and the gate, with your audience and voice left as fields to fill. `channel_check` reads a schedule row under either its schedule name or its id, and holds both to the same cadence and limit.
- **If your own `channels.md` or a piece's `social.md` still says `linkedin-feed`, change it to `linkedin`.** `channel_check` reports the old id as a channel the registry does not declare until you do. Nothing is renamed for you.

## 0.65.0 (2026-10-18)

- **Repurposing a long piece carries proof on its brief where a voice gate is installed.** The long branch of `repurpose` proves `brief.md` as a brief before it is written and again after every edit. The proof binds the brief's exact bytes and version, a style hit shows as advice and never blocks, a mistake in the proof keeps the brief from being written, and with no kill list the stage says "Familiar unavailable" and writes nothing. The receipt approves no word in the brief; the companion piece's words are still proved at `draft`. Without a gate nothing changes and the stage says so.

## 0.64.1 (2026-10-18)

Bug fixes and updates.

## 0.64.0 (2026-10-18)

- **Publishing and repurposing carry proof where a voice gate is installed.** `publish` proves each finished post, with its link built, before it shows anything as ready to schedule, whether it schedules, hands off or only prints the text. `repurpose` runs the same proof on every post it reaches through `social`. A style hit shows as advice and never blocks; a mistake in the proof keeps that post out of the schedule, and with no kill list the stage says "Familiar unavailable" and schedules nothing. Neither stage changes a word of approved copy. Without a gate nothing changes and both stages say so.

## 0.63.0 (2026-10-18)

- **Drafts and line edits carry proof where a voice gate is installed.** `draft` proves the draft against your voice files before it is written and again after every edit it makes, and `line-edit` proves each rewritten line before the report is written. A style hit shows as advice with its rule and never blocks. A mistake in the proof stops the stage, and with no kill list the stage says "Familiar unavailable" and writes nothing. Without a gate nothing changes and both stages say so.

## 0.62.1 (2026-10-18)

- **The humanizer drift check no longer reports "none missing" when a sign has no rule.** `scripts/humanizer-check.py` now counts a humanizer pattern as covered only when your style rules have the numbered rule with the same number and title words, so a sign with no counterpart is listed. When it cannot read either side it says it cannot tell instead of reporting a clean result. It still reports only; it adds no rules.

## 0.62.0 (2026-10-17)

- **Posts carry proof where a voice gate is installed.** `social` proves each finished post and first comment against your voice files before you see it at gate 2, and proves it again when a post changes afterwards. A short-form `repurpose` goes through the same stage. Without a gate nothing changes and `social` says the posts are unbound.
- **`social` reads your personal voice layer when that gate is there**, so the posts are written against the same files they are checked against.

## 0.61.0 (2026-10-17)

- **Titles and subject lines carry proof where a voice gate is installed.** `finalise` proves each title, subtitle, subject line and meta title or description against your voice files before you see it, and a reworded option is proved again as its next version. Without a gate nothing changes and `finalise` says the options are unbound.
- **`finalise` reads your personal voice layer when that gate is there**, so the options are written against the same files they are checked against.

## 0.60.0 (2026-10-17)

- **New installs keep their board in Notion.** `familiar init` now sets the board provider to Notion in the knowledge folder it creates. Add your database and token and `familiar board` shows your cards. A house that already chose a provider is left as it is.
- **The built-in board is deprecated.** It still opens and every piece still shows, and nothing has been removed. `familiar board` and `scripts/board.py` now tell you it is deprecated each time. Its removal, when it comes, will have its own entry.
- **Moving an existing house to Notion.** Migration: in `knowledge/board-provider.md`, set `- Provider: notion`, add `- Notion database:` with your database's ID or URL, and put the token in `FAMILIAR_NOTION_TOKEN`. Check it with `python3 scripts/notion_check.py`, then run `familiar board`. To stay on the built-in board for now, set `- Provider: local`; the notice still shows.

## 0.59.0 (2026-10-17)

- **Write the first draft yourself, if you want to.** Before drafting, Familiar offers a choice: it drafts from your outline and notes, or you write and it only edits and challenges. The default stays as it was, and the offer is made once per piece.
- **See how much of a published piece is yours.** When you teach Familiar from a draft and the version you published, it now also reports the share of the published sentences that you wrote or rewrote, for that piece and as a trend across pieces. It is a count with no target.

## 0.58.0 (2026-10-17)

- **What you cut stays cut.** The draft, both edits, social and learn now check their output against the cuts you marked dead, the options you chose against and the rules you rejected. If something comes back, it is flagged with the original kill and the reason you gave, so you can say whether anything has changed. Nothing is removed for you and nothing is blocked.

## 0.57.0 (2026-10-17)

- **Editor reports that point at your words, not at praise.** After an edit report is written, Familiar checks it for a compliment or agreement opener that quotes no line, and for a finding that quotes none of your draft. A specific "this works" that quotes the line is left alone, and a report is never required to find a fault.

## 0.56.0 (2026-10-17)

- **See where the draft sounds equally sure of everything.** After drafting, Familiar marks any run of three or more flat claims in a paragraph that carry no source, quote or hedge, so the weak paragraph stands out from the strong one. It points at where to look and cannot say whether a claim is true; nothing is changed or blocked.

## 0.55.0 (2026-10-17)

- **Experience in the draft is yours to confirm.** Familiar has no lived experience, so after drafting it flags every first-person, sensory, anecdote or joke-shaped sentence that does not trace to your notes and turns it into a question for you: where did this come from? Whether a line lands stays your call; this only makes sure you are asked.

## 0.54.0 (2026-10-17)

- **Your own sentences stay yours in the draft.** Sentences you wrote in your notes now go into the draft as written, and once the draft is done Familiar lists the ones it reworded, each beside the sentence that replaced it, so you can put your wording back or let it go. Nothing is restored or changed for you.

## 0.53.0 (2026-10-16)

- **See open claim flags before you name the piece.** If your research tool left a list of claims that need a source, finalise now shows it first: the ones you have not yet kept or dropped, and the ones you kept that still have no source in the piece. Nothing is blocked, and the list is never edited.

## 0.52.0 (2026-10-16)

- **Hand finished posts to a scheduler of your own.** Set `scheduler: handoff` and publish still builds every link, counts each post and asks you once, then writes the finished posts into your social file for your own tool to schedule, instead of calling a scheduler itself. Each one is marked as handed off, so nothing is queued twice.

## 0.51.0 (2026-10-16)

- **A post that times out is not sent twice.** Publish now notes each post in your social file before handing it to the scheduler, then swaps the note for the post's id. If the scheduler never answers, it looks in the queue for that exact post instead of trying again, and if it cannot tell, it marks the post unresolved and leaves the call to you.

## 0.50.0 (2026-10-15)

- **See what a rewrite costs before you take it.** The line edit and the developmental edit now compare each of your lines with the rewrite suggested for it, and note what the polish gives up: a contraction written out, a spoken idiom dropped, short sentences joined, a line much longer or shorter. The note sits under the finding, so the cost is in front of you before you say yes. Nothing is changed or blocked, and a rewrite that is flagged is still yours to take.

## 0.49.0 (2026-10-13)

- **A first pass for AI tells.** The draft and line edit now start by running `scripts/tell-check.py`. It marks the phrases your style rules name, anything on your kill list (a `killed.md` of phrases you have ruled out), and groups of three that may be there for rhythm rather than meaning. Each mark gives the line and asks whether the words earn their place; you decide. Add a phrase to your style rules and it is checked from then on.

## 0.48.0 (2026-10-04)

- **The outline reads your research.** If a research tool leaves a `signals.json` in the piece folder, the outline uses up to five signals as evidence, each cited by its own sources. Every structure says which signals it uses and which it leaves out, and anything the research left unresolved is shown to you and not used.

## 0.47.0 (2026-10-01)

- **Sharper context questions.** When Familiar prepares interview questions, the bigger-context prompt now also asks "what is this a rerun of?". A historical parallel has to come with a named precedent, a source and a date. If the evidence is missing, Familiar records a source gap instead of inventing a parallel or asking you to remember the source.
- **The interview reads your theme's evidence line.** Before asking anything, it reads the theme the piece serves and its evidence line, including any comparison baseline you have declared (what changed since when). It never infers a baseline; if none is declared, it says so and carries on.

## 0.46.0 (2026-09-27)

- **Is the idea new?** After the interview, and again in the developmental edit, Familiar says whether the piece's central claim is established practice, a useful reframe, or something new, and says so plainly when the evidence is too thin to tell.
- **What readers are asking.** An optional check before the interview collects the questions real readers ask in public, with a link for each, and turns them into two or three angles to choose from.
- **When to publish.** A new step suggests when an article or newsletter should go out, from publishing windows you set once. It suggests a time; you send it.

## 0.45.4 (2026-09-25)

Bug fixes and updates.

## 0.45.3 (2026-09-21)

Bug fixes and updates.

## 0.45.2 (2026-09-20)

Bug fixes and updates.

## 0.45.1 (2026-09-19)

Bug fixes and updates.

## 0.45.0 (2026-09-19)

Bug fixes and updates.

## 0.44.0 (2026-09-17)

Bug fixes and updates.

## 0.43.0 (2026-09-17)

Bug fixes and updates.

## 0.42.0 (2026-09-17)

Bug fixes and updates.

## 0.41.0 (2026-09-17)

Bug fixes and updates.

## 0.40.1 (2026-09-17)

Bug fixes and updates.

## 0.40.0 (2026-09-14)

The AI-tell list follows humanizer 3, strongest tells first.

**What this gives you:**

- **Fewer false flags.** The five strongest tells are flagged on sight. Weaker
  ones, like a single dash or a passive sentence, are flagged only when other
  tells share the passage, and the line edit says which.
- **The current list.** Humanizer's twenty-five patterns and its word list,
  credited and with examples, followed by Familiar's own tells.
- **Every flag names its pattern**, so you can look it up and see why it counts.
- **Your voice is protected.** The list now names what the line edit leaves
  alone: an unusual detail, mixed feelings, a real aside.

## 0.39.0 (2026-09-13)

The board can wear your publication's colours.

**What this gives you:**

- **Your palette and type on the board.** Name your colours and fonts in
  `board.md`, alongside the rest of your settings, and every page of the board
  uses them.
- **Any Google font, and the size you read at.** Name families under
  `Google fonts:` and the board loads them; `Text size:` sets the draft's text.
  Nothing is fetched unless you name a font.
- **Light when you want it light.** `Scheme: light` keeps the board light even
  when your computer is in dark mode.

## 0.38.0 (2026-09-13)

The board is somewhere to work on a piece, not only to find it.

**What this gives you:**

- **Write in the draft on the board.** Run the board with `--serve`, open a
  piece, click into any paragraph and type. It saves itself, and earlier
  versions are kept beside the piece.
- **Comment the way you would in a shared document.** Select any words and say
  what should change, or write your own version. Comments wait until you send
  them to your agent, one at a time or all at once.
- **Suggestions come back marked up.** Your agent's rewrite appears beside the
  paragraph with the changes shown, to accept, edit, reply to or reject, as many
  rounds as it takes.
- **Edit reports sit beside the words they are about**, and one click sends a
  finding to your agent.
- **It will not write over another editor.** If the draft changes somewhere else
  while the page is open, saving stops and what you typed is kept.

## 0.37.1 (2026-09-10)

Bug fixes and updates.

## 0.37.0 (2026-09-10)

The first thing worth telling Familiar is who you write for.

**What this gives you:**

- **It asks once, after it has shown you something.** Stand in a project and
  Familiar reads its history first, the way it always has. Then, once, it asks
  who you write for. Everything else it gathers has to build up over weeks;
  this you already know on your first evening, and it is what sorts the rest.
- **It never asks twice.** Once you have answered, the question is gone from
  every screen. It also stops appearing lower down the same screen it was just
  asked on, which it used to do.
- **Your reader has its own line in what Familiar has to work from.** Sitting
  above projects read and build logs, because it comes before them.
- **A finished positioning file no longer hides an empty reader.** That file
  could read as done while the part saying who you write for was untouched.
  Familiar now looks at that section rather than the whole file, and the
  checkup says so plainly.
- **Readers are no longer filed under "later".** They sit next to the one
  reader they grow out of, because harvest now sorts everything it finds by
  them. The business-development cap is still further down; nothing reads it
  until you ask for it.
- **Nothing is required before you start.** Skip the question and Familiar
  carries on, writes for the one reader it has, and tells you it is doing that.
  No form, no setup screen, no progress bar toward being finished.

## 0.36.0 (2026-09-10)

Topics arrive sorted by who they are for.

**What this gives you:**

- **Ready topics are grouped by reader, not by idea.** Each of the readers you
  declared gets its own heading, with what the work actually offers that
  person underneath. The reader used to be a line of small print at the bottom
  of a topic; now it is the question the whole section is answering.
- **Each reader gets the thing they came for.** Somebody who wants an argument
  gets a claim they can use on their own work. Somebody who wants a method
  gets the steps and the thinking under them. Somebody who forwards your work
  gets one sentence that stands up without you in the room.
- **You can say what a win looks like, and it gets used as a test.** Your
  readers section now takes two more lines per reader: what they want, and
  what a win looks like. A topic aimed at somebody whose win is forwarding you
  on gets dropped if it only makes sense to people who already know you.
- **A reader nobody wrote for is reported, not hidden.** If a fortnight of work
  gives one of your readers nothing, harvest says so and says what would
  change it. That is easy to miss otherwise, because the readers who quietly
  pass your work along never show up in replies.
- **Nothing to fill in before it works.** Leave the new lines blank and harvest
  writes for the one reader you already described, and tells you once. A first
  week gets a full set of topics, not an empty page.

## 0.35.0 (2026-09-07)

A note, without stopping.

**What this gives you:**

- **`familiar quip "..."` puts one line into today's entry.** It reads the
  project you are standing in, so there is nothing to name and nothing to
  open. Kept as you said it, under Quips, never tidied into a decision.
- **An agent working with you uses the wait.** A running build or a working
  subagent is a beat where a question costs you nothing, so that is when it
  asks its one question, and it tells you once that you can note something
  yourself.
- **Quips are their own section in the entry format.** A reaction in the
  moment and a considered decision are different evidence, and `harvest` can
  now tell them apart.

## 0.34.0 (2026-09-07)

Harvest listens for the themes you declared.

**What this gives you:**

- **Harvest files what it finds under your themes.** Every finding carries the
  `id` of the theme it belongs to, so the list you get back is sorted by what
  you already said you write about.
- **It tells you which themes nothing touched.** A theme you declared and
  nothing you built spoke to is either a gap in the work or a theme that has
  stopped being true, and the report says which ones without telling you what
  to do about it.
- **Anything that fits none of them is offered, not dropped.** It keeps its
  place in the findings and lands in `knowledge/proposals/` as a candidate
  theme, for you to take or leave in `themes.md`.

## 0.33.0 (2026-09-07)

Adding a project to Familiar is one command.

**What this gives you:**

- **`familiar log add <project>` finishes the job.** It asks once where your
  build logs should live, remembers the answer, and every project after that
  goes straight there. The log is what `harvest` reads to bring you topics and
  what `case-study` turns into a brief, so a project you have added is a
  project those can draw from.
- **The log block lands in the project's own instructions.** Entries get
  written while you work, when the reasoning is still there, rather than only
  when a session ends.
- **A folder of your own is the offered default.** Build logs carry candid
  notes and plan of record, and that is a different thing from the code they
  sit beside.
- **Hook settings stay out of your commits.** The file records a path on this
  machine, so it is excluded locally and there is nothing to notice.

## 0.32.0 (2026-09-05)

Familiar can check in with you.

**What this gives you:**

- **A check-in at the start of a session, once a week.** If it has been quiet,
  Familiar says so in one line, for a project it has read before or one it
  has not, and offers to run itself. Nothing runs until you say yes.
  `knowledge/checkin.md` turns it off, or changes how often it asks.
- **A repo can opt itself out.** A line in that project's `.familiar` file,
  `engage = off`, keeps Familiar from speaking there on its own. A `familiar`
  you run yourself still works.
- **On automatically with the Claude Code plugin.** The skills CLI and a
  clone need one command instead: `familiar checkin on`.

## 0.31.0 (2026-09-05)

The first job is gathering context. Writing is offered, never assumed.

**What this gives you:**

- **Observations from a single project.** `familiar` now ends its first
  screen on what one repository's history supports on its own: facts with a
  contrast in them, each with its dates and commit ids and none with an
  interpretation. "Tagging was undone 14 days after it shipped." "Half of all
  commits changed the changelog." Under them, a count of what Familiar has to
  work from and the commands that gather more, with `familiar engage --all`
  reading your other projects after a yes. Themes come from `harvest` once
  there is more than one source; pieces come from you.

## 0.30.0 (2026-09-05)

The project is the front door.

**What this gives you:**

- **Stand in a project and run `familiar`.** It reads the git history first,
  says what the project has been about, shows the commits that carried their
  reasoning, and writes the digest where your agent finds it. The voice files
  are needed before a draft, not before this, and the first run says so once.

## 0.29.0 (2026-09-05)

The reflection questions are rebuilt.

**What this gives you:**

- **The reflection bank is rebuilt around who, what, when, where and why.**
  Forty questions under five headings, picked for the week that actually
  happened: a shipping week gets a shipping question, a writing week a writing
  one.

## 0.28.0 (2026-09-05)

Familiar reads a project's history and finds the stories in it.

**What this gives you:**

- **Familiar finds the story in a project's history.** Run it inside any repo
  with no piece open and it reads the commits, says what the project has been
  about, and offers three to five stories worth telling, with `familiar
  case-study project` and `scripts/project-digest.py` behind it. Ask, and it
  will read every project you have.

## 0.27.0 (2026-09-05)

Familiar picks the stage.

**What this gives you:**

- **Familiar picks the stage itself.** It reads the piece you are in, says
  where it stands, and carries on from there. If nothing exists yet it starts
  from what you have, so the first thing you hear is where the work is, not a
  question about it.

## 0.26.1 (2026-09-05)

The update check reports plainly.

**What this gives you:**

- **`familiar doctor` reports the update check honestly.** A check that could
  not reach the releases page says so and tries again next time, rather than
  remembering a blank.

## 0.26.0 (2026-09-05)

Familiar can tell you when a newer version exists.

**What this gives you:**

- **`familiar doctor` can tell you when a newer Familiar exists.** Turn it on
  in `knowledge/updates.md` and it checks the public releases page once a
  day, saying newer, current, or that it could not tell. Off by default and
  nothing leaves your machine except a request for that page.

## 0.25.0 (2026-09-05)

The first run introduces the two loops.

**What this gives you:**

- **The first real run introduces the two loops, once.** Reflection, which
  asks you two questions about the work and records your answers in your own
  words, and session capture, which writes a build log as you go. One short
  note the first time, then Familiar gets out of the way.

## 0.24.0 (2026-09-05)

Themes are declared, in your words.

**What this gives you:**

- **Themes are yours to declare.** `knowledge/themes.md` names what you write
  about, who each theme is written for and what job it does, in words you
  choose. The writing stages read a theme's position and audience; search
  terms sit apart at the foot of the file and only `finalise` reads them.

## 0.23.1 (2026-09-04)

Build-log commands all answer to a project's name.

**What this gives you:**

- **Ask where a log is by name, from anywhere.** `familiar log` and the hook
  that writes your entries already took a project's name; the command that
  reports where its log lives now does too, so all three take the same thing
  and read it the same way.
- **A command that found nothing says so.** Asking for the log of a project
  that has none now reports that plainly, which is what anything checking
  before it writes needs to hear.

## 0.23.0 (2026-09-04)

A build log can live somewhere other than the project it describes.

**What this gives you:**

- **`familiar log move <project> <folder>` moves a log and records where it
  went.** A log worth keeping holds what broke and what it cost, which is not
  something you want in a repository strangers read, and hiding it from git
  leaves exactly one copy on one disk. Now it can live with your own notes
  while the project keeps being logged.
- **Everything that reads a log follows it.** The registry takes a path as
  readily as a filename, and the hook that writes an entry when a session ends
  asks the same resolver as every other command, so nothing needs telling
  twice.
- **A log named anything, anywhere, is still found.** Where nothing is
  recorded, the old behaviour stands: the first `*-LOG.md`, `*-PROGRESS.md` or
  `LOG.md` in the project folder.

## 0.22.0 (2026-09-04)

Every question waiting on you, in one place.

**What this gives you:**

- **`familiar decisions` lists every gate a stage has left open**, across all
  your pieces, newest first, with what each one is holding.
  `familiar decisions answer <piece> "..."` records your answer in your own
  words against that piece. Recording is not advancing: the next stage still
  waits to be asked.
- **A loop you have never opened gets introduced once.** Where a review or a
  ritual is still sitting in its template and the work that would feed it has
  been piling up, Familiar says so a single time, names the file that turns it
  on, and then never mentions it again unless you ask.
- **Commands find your knowledge folder wherever it is, every time they run.**
  Move a vault, work from a different machine, or install from a different
  folder, and the stages follow.
- **A folder you scaffolded and have not started is counted as one.** `familiar
  status` separates work in flight from folders waiting to begin, so the number
  you use to decide whether you have room for another piece means what it says.
- **Your recorded choices are read wherever you made them.** `learn decisions`
  now looks for option blocks inside the file a stage was writing at the time,
  which is where most of them are, as well as in `options.md` and the answers
  you record from the list above.

## 0.21.0 (2026-09-04)

Harvest works out how you write before it suggests what to write.

**What this gives you:**

- **Topics arrive in a shape you actually publish.** Harvest reads the pieces
  you have sent for their length and form, and your channel files for what each
  place is for, so a topic is proposed for a destination rather than as a
  generic piece. Where your house states a test for choosing between channels,
  that test decides, quoted rather than paraphrased.
- **The frame comes from your own files.** Each topic list opens with a few
  lines on how a piece of yours opens, what it does at the end, and what it may
  not carry, each one citing the file it came from, so you can see what the
  stage assumed and correct it in the file.
- **Your cutting room is read.** A cut you flagged `reusable` is material you
  already judged good and already said belongs elsewhere, with your reason
  attached. Those are offered alongside the topics; a `blocked` cut is named
  with what it is waiting for.
- **Nothing is assumed about the shape of your writing.** A field with no
  evidence behind it says so instead of taking a default, because a default is
  how one writer's habits become everyone's. A writer who has sent nothing yet
  is told the shape is what the house says it will be, not what it has been.

## 0.20.0 (2026-09-04)

Harvest works on your first week, not just your fiftieth.

**What this gives you:**

- **One project is enough.** A theme can rest on two moments in the same
  project when something real changed between them, so a fortnight that
  contains a decision you reversed gives you as much to write from as four
  repos would. With no build logs at all it works from the pieces you have
  sent, your reflections and your clips.
- **It reads what you have already written.** Harvest now reads your piece
  folders, so a position you have published is named as published rather than
  offered back to you, and a topic you turn down is recorded and not raised
  again. A topic whose evidence could not go out says so while you are
  choosing, rather than at the gate three stages later.
- **Clipping works end to end.** `familiar inspire "a line" --url X` saves the
  clip beside your knowledge folder, and harvest reads it from there and
  connects it to what your logs are already saying.
- **Your build logs are found from wherever your knowledge lives.** The
  registry is read through the same path resolution as everything else, so
  `familiar log` and `familiar harvest` list every registered project on any
  machine, including logs that are not named `*-LOG.md`.
- **Your reflections travel only as far as you want.** Harvest quotes them to
  make a topic writable, and `Quote reflections in patterns: citation only` in
  `knowledge/reflection.md` cites the date instead. `patterns.md` says where to
  keep it.

## 0.19.0 (2026-09-04)

Content safeguards in Familiar

**What this gives you:**

- **Write about client work without holding your breath.** Name the things that
  must never leave your desk once, and Familiar will not schedule anything that
  contains one. You stop carrying the list in your head while you draft.
- **A safeguard you will not switch off.** Names and money stop a publish;
  anything that is usually fine gets a quiet note and leaves the judgement to
  you. It stays out of the way until it matters.
- **Silent until you want it.** Nothing changes for anyone who does not use it.

**If you are upgrading:** create `knowledge/never-publish.md` in your own
knowledge folder and fill it in. Keep it with your other knowledge files, never
in a public repo.

## 0.18.0 (2026-09-04)

Harvest reads what you said about the work, not only what you did.

**What this gives you:**

- **Your reflections are part of the harvest.** It reads them alongside the
  build logs, so the topics it offers come back in your own words, and it
  names the places where an answer you gave contradicts an earlier one.
- **Every topic arrives ready to talk from.** The position, the two projects
  that answer it differently, one sentence you already wrote that could survive
  into the draft, and the one thing still missing. It picks one and says why,
  because on a low day the choosing is the cost.
- **Harvest shows you what it found.** It offers the themes and the topics at
  the end of the run, so the findings reach you without opening a file.
- **`patterns.md` keeps a ledger.** One dated line per harvest, naming what was
  added and what was demoted, so a theme can be watched strengthening or fading
  across runs.
- **`familiar log add` does the whole job.** It registers the project, creates
  the log and wires the hooks that write an entry when a session ends or
  compacts, whichever command you reach for.

## 0.17.0 (2026-09-02)

Three ways in, and a new piece starts by asking rather than by waiting.

**What this gives you:**

- **Three commands, one per way a session starts.** `/familiar-new-piece` when
  you are beginning something, `/familiar-board` when you are picking something
  back up, `/familiar-harvest` when you are looking for what to write about.
  Everything after that is a conversation: tell the agent what you have, a
  draft, notes, an idea, and it picks the stage.
- **`/familiar-new-piece <slug>` goes straight into the interview.** It makes
  the folder, the notes file and the context log, then starts asking. The piece
  begins where you are, rather than at a scaffold waiting to be picked up.
- **`familiar status` leads with what is working.** Your voice files, the
  pieces in flight, your social schedule and whether reflection is on. It names
  a file that is still a template when that is what stands between you and a
  draft.

---

## 0.16.0 (2026-09-02)

Writing you already have gets a way in, and every post gets a pass before it
ships.

**What this gives you:**

- **Bring a draft you already wrote.** `familiar bring <path>` walks a piece you
  already have section by section, saying what each part is doing rather than
  what it says, then names the argument it actually makes against the one you
  meant. Where a draft promises three things and delivers one, that is the first
  thing it tells you. Your file is copied in and never edited.
- **Draft editing flexibility.** Challenged runs the pipeline from the interview
  on. Tidied carries your words straight across to the line edit, sentence for
  sentence. You choose at the gate.
- **Social post editing.** `familiar social-edit` reads a post for whether it
  says one thing, whether it makes sense to someone who has not read the piece,
  and whether it ends on a thought or trails off into a link, all against your
  own house rules. When a post is really two posts, it writes out the viewpoints
  the material supports in full and asks what you actually think.

---

## 0.15.0 (2026-09-01)

Bug fixes and updates.

---

## 0.14.1 (2026-09-01)

Bug fixes and updates.

---

## 0.14.0 (2026-09-01)

Bug fixes and updates.

---

## 0.13.0 (2026-09-01)

Familiar now knows where your files are, and says so.

**What this gives you:**

- **Your writing rules get read, instead of the blank ones that ship with the
  tool.** Familiar comes with a `knowledge` folder full of templates, and most
  people keep their real, filled-in versions somewhere else. Nothing told the
  stages that, so a stage could quietly read the blanks, fall back to defaults
  for things like spelling, and hand you an edit against rules that were not
  yours. Now the location is written down, so every stage reads the same files
  you filled in.
- **One place to say where things live.** A `.familiar` file next to the tool,
  or the environment variables you may already have set. Both are read by
  everything now, rather than by one script that happened to know.
- **Every command carries the answer.** When you install, the resolved location
  is written into the commands themselves, so a stage is told where your files
  are rather than working it out. If it ever lands on the templates, it now says
  so out loud instead of proceeding.
- **The board stops needing to be told.** `board.py` with no arguments finds
  every folder your pieces live in, including more than one.
- **`python3 scripts/paths.py`** prints what resolved and whether it found your
  files or the shipped templates. Worth thirty seconds when an edit feels wrong.

---

## 0.12.0 (2026-09-01)

The interview notices when you are running out of road, and does more of the
work instead of less.

**What this gives you:**

- **It offers you a choice when writing an answer gets expensive.** Answers get
  shorter as an interview goes on. That is not you losing interest, it is
  composing costing more, and it costs most when you are tired, which is often
  exactly when you sat down to write. When an answer comes back much shorter
  than the last two, or general where a specific was asked for, the next
  question arrives as two to four options instead. One letter is a complete
  answer.
- **The options come from what you already said.** Never from somewhere else,
  and there is always an "or something else", so a pick can never quietly
  narrow your piece down to whatever the tool happened to think of.
- **It goes back to open questions when your answers lengthen again.** This is a
  fallback and not a mode. The picks carry the stretch where composing is
  expensive, and the open questions are where an interview surprises you, which
  is most of what it is for.

---

## 0.11.0 (2026-09-01)

The things you cut stop disappearing.

**What this gives you:**

- **A cutting room for every piece.** Material gets cut for good reasons and it
  is still good material. A statistic dropped because your argument moved is
  still true. A section cut because it is really its own piece is a piece nobody
  has written down. Anything substantial that comes out of a piece is now
  recorded in `cuts.md` with one line on why.
- **Three flags, and they do the work.** `dead` means wrong and settled, so a
  later stage will not propose the same thing again. `reusable` means right, but
  not here. `blocked` means right and wanted, waiting on a source or a
  permission or a decision you have not made yet.
- **The board shows you what is waiting to be revived.** A piece with reusable
  cuts carries a count on its card, and its own page lists them with the reason
  each was cut. The idea you had to drop stops being something you have to
  remember and becomes something the board tells you about.
- **Nothing is ever deleted from it.** When a cut does become a piece, its flag
  changes and it names where it went, so the trail stays readable.

---

## 0.10.0 (2026-09-01)

Familiar can now learn from the choices you make, not only the edits you make.

**What this gives you:**

- **A third way of learning your voice: `learn decisions`.** Until now Familiar
  learned by comparing its draft against what you actually published. That only
  ever catches what you changed. It cannot catch what you chose, because
  choosing happens before there is any text to compare. This reads the reasons
  you gave when you picked between options and turns the ones that recur into
  proposed rules.
- **Three occurrences before anything becomes a rule.** One pick is a
  preference. Two is a coincidence. Below three it is listed as something to
  watch, with the picks attached, and said plainly not to be a rule yet.
- **The most useful thing it can find is a contradiction.** If a reason you gave
  goes against what your voice guide says, it comes back to you named as a
  contradiction. Either the guide is out of date or you have changed, and only
  you can say which.
- **Reviews get offered instead of remembered.** Turn on `voice-review.md` and
  Familiar will mention, once, at the end of a stage, that enough decisions have
  built up to be worth a look. Off by default. The cadence is a floor rather
  than an alarm, and a missed review costs nothing because the evidence keeps.
- **It proposes, never applies.** Same gate as everything else here. You accept,
  reject or rewrite each rule, and the proposal file stays as the record either
  way.

---

## 0.9.0 (2026-09-01)

The choices you make while writing are written down, with your reason beside
them.

**What this gives you:**

- **Options arrive as finished text.** Where a stage has more than one good
  answer, each one is written out in full in the piece, with a line on what it
  buys and a line on what it costs. You read them and pick, in seconds.
- **Two to four of them.** One is a recommendation wearing a disguise. Five is a
  shrug.
- **Your reason is kept next to your choice.** One line, in your own words. It
  is never written for you, and if you did not give one it says so.
- **The ones you turned down stay in the file.** A later stage can see that a
  thing was considered and rejected, rather than proposing it again.
- **`voice-review.md`**, for reading all of that back later. Off until you turn
  it on, and the cadence is a floor rather than an alarm. What it turns on
  arrives in the next release.

---

## 0.8.0 (2026-09-01)

Naming a piece is now its own step, at the end, where it belongs. And the piece
gets a way to be found before anyone starts making posts about it.

**What this gives you:**

- **The title comes last, because that is when you know what you wrote.** There
  is a new step, `finalise`, that runs once the writing and editing are done. It
  reads the finished piece, tells you in one sentence what it actually argues,
  which is not always what you set out to argue, and offers three titles drawn
  from the piece's own strongest lines. Each one comes with what it buys you and
  what it costs. The working title from the draft is treated as one candidate
  among three with no head start, because by then it has had the whole edit to
  become familiar, and familiar is not the same as right.
- **Your subject line is a different decision from your title.** A title labels
  the argument for somebody already reading. A subject line has to earn the open
  from somebody who is not. The same words rarely do both jobs, so `finalise`
  asks for them separately and records which kind you picked, so you can see a
  pattern across issues instead of guessing every time.
- **Being findable is part of finishing.** Slug, description, headings, links to
  your own related pieces, and the one thing a person might search that this
  piece deserves to answer. If you keep your own notes on search, it works from
  those rather than telling you what it thinks. And it will never trade a
  sentence you chose for a better ranking: anything that would change your
  writing arrives as a suggestion you can refuse.
- **Posts cannot be made for a piece that has no name yet.** Repurposing and
  social both stop and point you at `finalise` if the title is still provisional.
  Scheduled posts that point at a title you later changed are a quiet mess, and
  this is the cheapest possible way to not have it.
- **Refining 0.7.0.** That release settled the title during the developmental
  edit. It now waits until the line edit is done too, so the title is chosen
  against the finished piece. The developmental edit leaves it alone and says
  so.

---

## 0.7.0 (2026-09-01)

Two changes that came out of using it. Your piece stops drifting towards a title
you picked too early, and the edit reports open somewhere you can actually read
them.

**What this gives you:**

- **A title can no longer steer the piece.** Familiar used to write a
  finished-sounding headline at draft stage, before the argument had settled.
  That headline then pulled every later edit towards it, and the piece ended up
  serving a direction the writing was not going. The drift is hard to spot,
  because each individual edit looks like an improvement. Drafts now get a plain
  working title that labels the argument and is meant to be dull. The real title
  gets chosen at the developmental edit, once there is a finished argument to
  name, with options drawn from the piece's own strongest lines. Until you
  settle it, no stage is allowed to edit the piece to fit its headline. If a
  section fits the argument but not the title, the title is the thing that is
  wrong.
- **The edit reports offer to open themselves.** A developmental or line edit
  hands you a report you work through by hand, usually with the draft open next
  to it. That is not a thing you can do in a terminal. Familiar now asks once,
  at the end of an edit, whether to open the report and the draft together. Yes
  or no. Say no and it drops it and does not ask again.

---

## 0.6.0 (2026-08-31)

Familiar goes all the way to scheduled now, and it works the same whether or not
you run it inside anything else.

**What this gives you:**

- **Publishing, as its own step.** `/familiar-publish` takes the posts you
  already approved and schedules them. It is separate from `/familiar-social`
  on purpose: you can schedule a day later, or a week later, without anyone
  reopening copy you already said yes to. It reads only what you chose; posts
  you held back cannot be scheduled by accident.
- **A post that fits still fits once the link is on it.** Links are built,
  tagged and counted before anything is scheduled, in that order. A post that
  fits at 291 characters is 337 once its tracking parameters are on the end,
  and that is the thing this stops. Over the limit, Familiar stops and tells
  you by how much. It never trims your words to make room; the only cut
  it will offer is to the tracking parameters, which you did not write.
- **A scheduler is optional.** Buffer works out of the box if you connect it.
  Turn it off, or never turn it on, and you get a clean table of every post
  with its channel, time and finished text, ready to paste.
- **It tells you what the scheduler cannot do.** A link that belongs in a
  pinned first comment comes back as a short checklist with times, because
  schedulers create posts and not comments. The link stays where you put it.
- **Familiar no longer assumes where it is running.** Every stage works on its
  own, with no vault and no other tools, and every one of them installs. If you
  do run it inside Dex, Dex adds what it can and says so in one short profile.

---

## 0.5.0 (2026-08-31)

Familiar now sits beside the work itself. Captain's Log has been folded in.

**What this gives you:**

- **A build log for every project, not just the ones you remembered.**
  `familiar log` scans your projects folder and shows which keep a build log
  and which shipped this week without one. `familiar log add <project>` wires
  the automatic entry, written when a session ends or compacts, and records
  the log's filename so one called anything at all is found. The format stays
  one block you can paste into any project.
- **Reflection, on your cadence.** Two questions about how the work is going,
  answers recorded word for word. Opt in and pick weekly, fortnightly or
  monthly in `knowledge/reflection.md`, edit the question bank there too.
  Familiar offers one at the end of a stage when one is due, once per session,
  and drops it the moment you are not in the mood. Off means off.
- **Threads that notice you changing your mind.** Ideas you are developing get
  worked into every second or third reflection from a new angle, and when an
  answer contradicts an earlier one, Familiar says so and asks. That is where
  a view actually changes, and it is the hardest thing to catch yourself.
- **Your answers stay yours.** Reflections live in a private folder you name,
  never in this repo, and the nudge is a quiet notification that always writes
  a log line so you can tell it ran.
- **Captain's Log is archived.** Its build-log format, hook, reflection ritual
  and design notes all live here now, and the old repo points this way. Nothing
  it did has been dropped.

## 0.4.2 (2026-08-30)

The board is a real command now, and you can tidy it, not only read it.

**What this gives you:**

- **`/familiar-board`.** It installs with the rest, so the board is one command
  rather than a script you have to remember the path to.
- **Archive and delete, from the board.** Run it with `--serve` and every card
  gets Archive, which moves the piece out of the way and can be undone from the
  toast or the archive drawer, and Delete, which removes the folder after a
  confirmation naming the piece.
- **Anything you have sent is safe.** A piece with a `final.md` shows no delete
  control, and the server refuses one even if asked directly. That file is the
  record of a piece that exists in the world, and it is what the learn stage
  reads to teach itself your voice.
- **The server stays on your machine.** It binds to localhost, mints a fresh
  token each run so no other page in your browser can reach it, and will only
  act on pieces it just listed rather than on any path it is handed.
- **Fixes.** Page files are named safely, so a piece folder with a space or an
  ampersand in its name still opens. An empty `draft.md` no longer counts as a
  draft and gets sent for a developmental edit. Pages for pieces that no longer
  exist are swept on every build. A slug used as a title is no longer Title
  Cased into things like "No Fm".

## 0.4.1 (2026-08-30)

The board says what each piece needs, and covers pieces kept in more than one
place.

**What this gives you:**

- **Columns you recognise.** Thinking, Writing, Editing, Ready, Sent. They
  describe the state of the writing rather than which Familiar stage ran last.
- **Every card says what is next.** When a stage left a note in the context
  log, the card quotes it. When none did, the card works it out from the
  files: run the interview from the questions, ask for three structures,
  resolve four brackets, work through the line edit. No card is blank.
- **Pieces in more than one place.** Pass `--pieces` once per folder, or set
  `FAMILIAR_PIECES` to a colon-separated list, and each card says which folder
  it came from. Useful when a vault and a separate newsletter repo both hold
  work in flight.
- **Titles found where they really are.** A draft with an editor's note above
  its frontmatter now shows its real title rather than falling back to a
  heading from the notes.

## 0.4.0 (2026-08-30)

See everything you have in flight, on one board.

**What this gives you:**

- **A board of every piece.** `scripts/board.py --open` writes a static page
  with a column per stage and a card per piece: title, date, the first thing it
  actually says, how long since you touched it, and how many brackets are still
  unresolved. Pieces that have been sitting are marked.
- **The decision waiting on you, in your own words.** Each card carries the
  decision gate from that piece's context log, quoted rather than summarised.
- **One page per piece, for coming back cold.** Click a card and you get what
  it argues, what is waiting on you, every unresolved `[NEEDS SOURCE]` and
  `[ASK THE WRITER]` listed out, the folder path and the next command, then the
  notes and outline folded away, then the draft. Enough to pick up a piece you
  have not opened in a month.
- **Local, static, and it changes nothing.** Plain HTML on your own machine. It
  reads your piece folders and writes a `.board` folder beside them. Nothing is
  sent anywhere, and no key is needed.

## 0.3.3 (2026-08-30)

Each piece keeps its own context log, so a piece is self contained.

**What this gives you:**

- **The log lives with the piece.** Every stage now appends to
  `SESSION-CONTEXT.md` inside the piece folder rather than one shared file at
  the project root. Moving or archiving a piece takes its history with it, and
  twenty pieces no longer share one stream. If you have an existing root log,
  split it by piece; every entry already names its piece in the heading, so
  nothing has to be guessed. Copy rather than move, and keep the original until
  you have checked.
- **Two wording fixes.** The developmental edit no longer says "revises each
  item herself", and the outline stage says piece where it used to say issue.

## 0.3.2 (2026-08-30)

The draft stage asks before it invents, and in Dex your voice files live in
your vault.

**What this gives you:**

- **Voice first, then ask, then invent only with permission.** Draft will
  not run on template voice files; it offers to learn from your published
  work instead. Gaps the outline flagged are asked about in one short list
  before writing. Anything it still does not have stays a bracket.
- **Your voice stays out of the public repo.** In Dex, the voice files live
  in `06-Resources/Familiar/knowledge/`, seeded from the templates on
  install and never overwritten. Pieces and learn proposals are in the vault
  too.

## 0.3.1 (2026-08-30)

The case-study stage reads your coding sessions, not only a build log.

**What this gives you:**

- **Start a piece from a session.** `case-study session` takes the most
  recent Claude Code session for the project (or a transcript path) and
  turns it into a brief and interview questions, the same as it does for a
  Captain's Log. Wrong turns are found in the moments you changed direction
  or corrected the assistant, and quoted.
- **A readable digest, kept.** `scripts/session-digest.py` writes the
  session into the piece folder as plain markdown: what was said, in order,
  tool use collapsed to a line each. Nothing interpreted. Everything from a
  transcript is marked reconstructed.

## 0.3.0 (2026-08-30)

Familiar runs inside Dex as a skill.

**What this gives you:**

- **`/familiar-custom` in your vault.** `dex/install.sh <vault>` installs it as
  a protected custom skill (Dex names them by folder, and the suffix is the
  protection). Every stage works the same; pieces are written to
  `04-Projects/Writing/` so they are searchable and backed up with the rest.
- **The vault helps.** People and companies named in a piece link to their
  pages, evidence marked "needs finding" is looked for in your notes first,
  and an open decision at a gate can become a task, only if you say yes.
- **Scored against Dex's own rubric.** The skill passes the mechanical
  checks and all four safety gates: distinguishable from its neighbours,
  no destructive step without confirmation, nothing leaves the machine
  without a gate, and it reads its output back before claiming done.

## 0.2.1 (2026-08-30)

Moving back and forth between stages is now the default, and any stage can
work on one section.

**What this gives you:**

- **Go back without starting over.** Run the interview again on a piece that
  already has notes and it reads them, tells you the current thesis, and adds
  to them. The same holds for every stage.
- **Rework one section.** Name a section, heading or paragraph and the stage
  works on that part only: `dev-edit the opening`, `line-edit section 3`.
- **Nothing is overwritten silently.** If a file already has content, the
  stage asks whether to replace it, add to it, or write a numbered variant
  beside it.
- **Resume at your pace.** On return it says in one line where the piece is
  and what the open decision was, and leaves the next move to you.

## 0.2.0 (2026-08-30)

Familiar learns your voice from what you publish, knows which of its rules
are only about English, and keeps its list of AI tells honest against the
most active list out there.

**What this gives you:**

- **A learn stage.** Point it at a folder of past issues and it drafts your
  voice files from evidence, with counts rather than adjectives. After each
  issue, hand it your final next to its draft and the edits you made twice
  become rules. Both propose; you apply section by section.
- **A social stage on your own cadence.** Fill in channels, days and times
  once. It builds one pool of candidates, you pick per channel, it proposes
  exact send times, and nothing is scheduled without a final confirm. With no
  scheduler connected it hands you a paste-ready list instead.
- **Languages.** The rules that are really about English (dashes, spelling,
  heading case) are marked and skipped when your house language is something
  else. A per-language file adds that language's own tells. There are none
  yet; pull requests from fluent writers are the way this fills in.
- **An honest tell list.** Once a week Familiar compares its own list against
  humanizer and opens an issue with anything new. Additions land one at a
  time with a real example. First adopted: "quietly" as a metaphor for small
  or unnoticed.
- **Install as a skill.** `npx skills add intentionaut/familiar` gives you one
  `familiar` command that takes the stage as its first word.

## 0.1.0 (2026-08-30)

The first public version. Six gated stages for writing about your own work,
with the voice files shipped as templates you fill in from your own writing.

**What this gives you:**

- **Six gated stages.** Case study, interview, outline, draft, developmental
  edit, line edit. Each stops and waits for you.
- **Reports, never rewrites.** Edits come back as the quote, the problem and
  the exact fix. Nothing is applied for you.
- **A bracket instead of a fabrication.** Wherever a draft would have
  invented a number or a quote, it leaves `[NEEDS SOURCE]`.
- **Your voice, as files.** Positioning, voice guide, style rules and
  canonical examples, each a template to fill in.
- **Works anywhere plain markdown works.** Claude Code, opencode, or pasted
  into a claude.ai Project.
