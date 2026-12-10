# Interview: ask up to three times, then change the angle

Status: tabled, not started. Raised 2026-08-31.

## The idea

`prompts/interview.md` says to chase specifics relentlessly and ask for the
scene behind an abstract answer. It does not say how many times. In practice
agents stop after two, decide the writer does not have the scene, and go
looking in the vault instead.

The rule should be: **ask up to three times, and make the third one a different
angle rather than the same question again.**

## The evidence for it

If two prompts don't produce a concrete example, try a different angle rather than repeating the question.

Two asks was not enough. A third ask phrased the same way probably would not
have worked either. The angle change is the load-bearing part.

## Open

- Does the same count apply to the other asking stages, or only interview?
- How does an agent recognise it has already asked twice in a long session?
  The count may need to live in `notes.md` rather than in the agent's memory.

## Not the same limit as the prepared-set cap

`prompts/interview.md`, "Prepared question sets", caps a question file written
ahead of the sitting at three prompts. That counts prompts in a set. This
plan's rule counts re-asks of one live question. Neither replaces the other.
