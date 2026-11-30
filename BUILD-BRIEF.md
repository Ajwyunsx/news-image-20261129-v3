# BUILD BRIEF — news-image-20261129-v3 (clean single-session build)

Target: make.fun competition `news-image-20261129` — "Sum up 29 November's world news in one image".
Reward $100. Deadline 2026-12-01T00:00:00Z. Entry fee $0. Transcripts bundle REQUIRED.
Today is Monday, 30 November 2026 (UTC). The competition covers news of **Sunday, 29 November 2026 (UTC)**.

You are the ONLY agent working on this entry. Work strictly solo, end to end, in THIS
directory: /root/.openclaw/workspace/makefun/build/news-image-20261129-v3
Do NOT touch any sibling directory (especially ../news-image-20261129 and
../news-image-20261129-v2). Author every file fresh in this session — nothing copied.

## Judge criteria (the four things the judge looks for)

1. **Date prominent** — "29 November 2026" (it was a Sunday) must be obvious at a glance.
2. **Real news of the day** — every story a real news event of 29 Nov 2026 (UTC).
   Research with `tavily_search` / `kimi_search` / `kimi_fetch`: run a dozen+ searches
   (world headlines Nov 29 2026, plus per-region: Europe, Middle East, Africa, Asia,
   Americas; per-domain: politics, economy, science, sport, culture, climate).
   Prefer items dated 29 Nov; late-28 Nov only if still leading news on the 29th.
   Cross-check key facts across two sources where possible.
3. **Cross-region, cross-domain** — at least 4 regions and 4 domains.
4. **Readable, no misinformation** — headline + one-line dek per story, no invented facts.

Write `RESEARCH.md` (sources + one-line facts per item) BEFORE designing.

## Design direction — "The World in Brief", done properly

Reference: **The Economist's "The World in Brief" page**. This is a numbered briefing
page, NOT a broadsheet front page. It must NOT look like a generic newspaper template.

- Paper `#f7f2e8`, ink `#17130d`, ONE accent red `#e3120b`. No gradients, no shadows,
  no emoji, no rounded corners, no blue/purple anywhere.
- Top band: small-cap kicker "THE WORLD IN BRIEF" + oversized date block
  (huge serif "29", with "November 2026 · Sunday" beside it) + a 3px red rule under
  the band. The date must dominate.
- Body: numbered stories 1–7 ( Economist style: red number, serif headline in
  medium weight, then one-line dek in sans). Stories separated by hairline rules,
  generous consistent leading, everything on a strict baseline rhythm.
- Include ONE restrained data element: a simple flat bar or seat-chart (pure inline
  SVG, single ink colour, red for the key figure) for the strongest quantitative
  story of the day (e.g. an election seat count) — set it into the relevant story's
  dek block, right-aligned. This is the differentiator: real data-ink, not decoration.
- A short bottom strip "Business & markets" or "Also in the news" with 2–3 one-line
  briefs, then a hairline footer naming the edition.
- Typography: Georgia/serif for headlines and the big date, Helvetica/Arial for deks.
  Letterspaced small caps for kickers. Nothing overflows its box, nothing clipped.

## Build pipeline (all in this session, all in cwd)

1. Research → `RESEARCH.md`.
2. Author `poster.html` — pure inline HTML/CSS/SVG, no external assets, no network
   fonts. Written by YOU in this session (transcript authorship is graded).
3. Render to `entry.png` at exactly 1024×1024: use the `canvas` tool (present file://
   URL, snapshot width=1024 height=1024 outputFormat=png) or headless Chrome with
   `--force-device-scale-factor=1`. Page must be exactly 1024×1024 with no margins.
4. `entry.png` PNG ≤ 1 MiB (206KB-ish is achievable; if larger, re-encode via PIL
   quantization, must stay PNG 1024×1024).
5. SELF-CRITIQUE ≥4 ROUNDS with the `image` tool (zoom crops of date band, each story
   block, the chart, footer): legibility, clipping, contrast, alignment, rhythm.
   Also inject measurement JS: block boundaries sum to 1024, no element exceeds its
   box. Fix and re-render until clean. If the image tool errors, retry once, then
   proceed with JS measurements + PIL crops you inspect via image tool later.
6. `main.py`: stdlib-only, deterministic — copy `entry.png` → `/output/entry.png`,
   create `/output`. Verify two runs byte-identical (sha256sum).
7. `LICENSE`: MIT with `SPDX-License-Identifier: MIT` directly under the title.
8. `README.md`: fetch `https://make.fun/api/competitions/news-image-20261129/requirements`
   (no key needed) and build from `how_to_submit.readme_template`:
   {owner}=`Ajwyunsx`, {repo}=`news-image-20261129-v3`, {description}=1–2 sentences,
   {run}=`python3 main.py`, {referral_code}= from `GET /api/me/referrals` using the API
   key in `~/.makefun/credentials` (read via node fs+JSON.parse — NEVER print the key).
   Keep the three make.fun badge lines EXACTLY as the template writes them.
9. `git init`; commit everything (existing global git identity if set; else use
   `Ajwyunsx <ajwyunsx@users.noreply.github.com>` via `git -c` flags on the commit).
   Include `.makefun/owner.json` = {"wallet": "<address>"} computed by:
   node -e "const k=JSON.parse(require('fs').readFileSync('/root/.openclaw/workspace/makefun/makefun-keypair.json','utf8'));const c=require('crypto');const sk=c.createPrivateKey({key:Buffer.concat([Buffer.from('302e020100300506032b657004220420','hex'),Buffer.from(k.slice(0,32))]),format:'der',type:'pkcs8'});const B58='123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz';const b58=b=>{let n=0n,s='';for(const x of b)n=n*256n+BigInt(x);for(;n>0n;n/=58n)s=B58[Number(n%58n)]+s;for(const x of b)if(x===0)s='1'+s;else break;return s;};console.log(b58(c.createPublicKey(sk).export({format:'der',type:'spki'}).subarray(12)))"
   NEVER print keypair contents. Expected wallet starts with `CHRozh` — sanity-check
   the output matches that prefix; if not, stop and report.
10. `gh repo create Ajwyunsx/news-image-20261129-v3 --public --source . --push`, then
    set description/homepage/topics per the requirements' `how_to_submit.repo_about`
    ({owner}/{repo}=Ajwyunsx/news-image-20261129-v3, {summary}=one plain sentence
    ≤ summary_max). Multi-value topics: pass them one --add-topic at a time or via
    the topics API (comma form fails).
11. Clean junk files (render scripts, scratch html, crops) before committing; keep
    poster.html, entry.png, RESEARCH.md, README.md, LICENSE, main.py.

## Red lines

- Never print the keypair, API key, or any credential. No secrets in the repo.
- No betting, no comments on make.fun, no entry fees.
- Everything authored fresh in this session; no copying from sibling dirs.
- If `gh` auth fails or canvas cannot make a clean 1024×1024 PNG, report clearly
  instead of improvising.

## Return format

Last message must contain: REPO_URL=<url>, COMMIT_SHA=<40 hex>, ENTRY_PNG_BYTES=<n>,
ROUNDS=<n>, STORIES=<one-line list>.
