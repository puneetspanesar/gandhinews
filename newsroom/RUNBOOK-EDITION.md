# Edition run (6:42 am, 12:42 pm and 5:42 pm IST; run names hourly-07, hourly-13 and hourly-18)

Read RUNBOOK.md first. Its top section, "The relaunched edition", wins over everything, including this file's older neighbours. Nobody is watching: never stop to ask a question. Decide, note the decision in the run record, carry on.

## 1. Setup
`source /home/claude/gandhinews/newsroom/scripts/setup.sh hourly-07` (or `hourly-13`, `hourly-18`). Every shell call starts fresh, so use full paths. Count the English pieces already published today (`published:` dated today in content/en) and stay within 12 for the day. Twelve is a ceiling, not a target: publish only pieces that meet the owner's three rules in RUNBOOK.md, and fewer when fewer qualify.

## 2. Choose 3 to 4 pieces (15 minutes at most): the day's news first
Owner, November 28, 2026: the runs were missing the day's biggest stories and filling the site with small notices. Choosing now starts from what India is reading.

1. Run `python3 /home/claude/gandhinews/newsroom/scripts/agenda.py gandhinews --content /home/claude/gandhinews/content/en`. Its first line shows the subjects repeated most across today's headlines; then the stories ranked by how many outlets carry them, with `OURS:` saying whether we have them. A subject at the top of the first line is the day's big story even when it is split across several groups.
2. The run's pieces come from the top of that list, in order: the biggest India stories in our seven sections that we do not have, or that have moved on since our piece. Skip only what our sections exclude (sport, entertainment, crime with no policy or court angle, weather, foreign news with no India angle).
3. For each, find the official record and read it: the bill or its statement of objects, the court's order or judgment (the court's own website, LiveLaw's PDF of the order is fine to find it), the regulator's report or order (FSSAI, EC, RBI), the ministry's press release or review, Parliament's bulletin or record, or the minister's, party's or company's own statement on their own website or account. A big story nearly always has one; look before deciding it has none. If there truly is none yet, the run takes the next story on the list and the big one is tried again next run.
4. A running story (a bill, a case, an election, a crisis) gets a new news piece for each real development, with `follows: <id of our earlier piece>` and `development: "<what is new>"` in the frontmatter, and an explainer when readers need the background (search content/en first: if we have the explainer, update it). Our earlier piece also gets a line pointing to the new one.
5. Only when the agenda is covered: an official release that the agenda does not show, if it changes something for many readers (money, rights, deadlines for millions). Small notices (stock limits for one commodity, a hosting bid, a small grant, an MoU, a single appointment) are never one of the run's pieces.
6. The front-page test for every piece: would it be on the front page of The Hindu or The Indian Express today? If not, drop it.
7. Re-pick the lead in `content/edition.json` (`lead`) as the biggest story of the day that we have; never leave yesterday's lead in place when today has a bigger story.

- Morning run: overnight developments in the running stories, the day ahead (Parliament, court listings), and an explainer on the day's big subject.
- Midday run: the morning's developments in the big stories, then the next-biggest stories we do not have.
- Evening run: the day's decisions in the big stories, a fact check when a claim in them is doing the rounds, and the tracker check (RUNBOOK.md, relaunch section).
- Spread across sections only after the big stories are covered: on a day dominated by one subject, two or three pieces on it are right.

## 3. Write
One piece at a time, yourself or with desk agents given the brief for that format in newsroom/briefs (ignore anything in a brief about sports, science or Parliament sections, the hourly homepage or markets). Each piece: the official source opened and read, quoted exactly and linked, `primary: true`; at least two other sources; `seo.title` of at most 60 characters; `section:` from the seven; the Hindi version written for Hindi readers with every fact, figure and quote of the English one. Explainers answer the question in the first two sentences (`shortAnswer`). Fact checks follow the method on /fact-check/methodology/.

## 4. Pictures
RUNBOOK.md section C. Every piece gets a picture; the piece that will lead gets a photograph, never a graphic.

## 5. Gate, editor, publish
Lead picture (owner, November 30, 2026): the lead sits on a black panel. When its photograph shows a person, the gate's `cutouts` step (newsroom/scripts/cutout.py) cuts the person out of the background and the front page stands them on the black; buildings, crowds and wide scenes keep the full photograph. For a lead, prefer a clear photograph of the main person in the story, at least 900px wide, head and shoulders in frame. If a cut-out looks wrong on the live page, set `"cut": false` on that photo's entry in content/photos.map.json.

RUNBOOK.md sections D and E: `bash /home/claude/gandhinews/newsroom/scripts/gate.sh`, the editor agent on every new piece, `apply_verdict`, the gate again if anything was held or fixed, then `bash /home/claude/gandhinews/newsroom/scripts/publish.sh hourly-HH "<summary>"`. A piece that fails is held; the rest are published. Then check the live front page and each new piece in both languages.

## 6. Report
ONE short SendUserMessage to Puneet: "Gandhi News, <morning, midday or evening> edition, <date>", then one line per new piece (format, section, headline), any tracker updated, any piece held and why, and any factual conflict or judgement call. If nothing could be published, say exactly why.
