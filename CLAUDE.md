# Auto Social — CLAUDE.md

Mobile-first social publishing dashboard for two brands: **StrategyDynamics** (+ MarketDynamics) and **Sealed** (the fitness app). A brand switcher at the top of the UI flips the whole workspace (and its colour theme). The StrategyDynamics side is a read/write UI over a Google Sheet; post generation (captions + designed graphic) and the thread generator run in this app (moved in from Make.com on 21 Nov 2026 — **no Make scenarios or Telegram bot are used any more**). The Sealed side is self-contained: screenshots in → Claude writes per-platform captions from `SEALED_BRIEF.md` → Buffer. **X/Twitter was dropped on 2 Oct 2026** (zero engagement) — no X field, button or channel anywhere; sheet columns I/R still exist positionally but are never shown or sent.

**Social picture work starts here.** This repo's session is the hub for anything to do with the evergreen post pictures for StrategyDynamics, MarketDynamics and Sealed: new or changed pictures, captions, one-off posts, the posting schedule. Follow `visuals/WORKFLOW.md` (start at "Adding or changing visuals later"); it says when to message a product session for new screens and what only Sean can approve.

## Stack

- **Runtime**: Node.js ≥ 18
- **Backend**: Express 4 (`server.js`, single file, ~250 lines)
- **Frontend**: Single static HTML file (`public/index.html`) — vanilla JS, no build step, no framework, no bundler. Styled to install as an iOS home-screen PWA.
- **Data store**: Google Sheets (via `googleapis` service-account auth) — the `Posts` tab is the source of truth.
- **External APIs called from the server**:
  - Google Sheets API (`spreadsheets.values.get` / `batchUpdate`)
  - Buffer GraphQL (`https://api.buffer.com`) for publishing + insights
  - Anthropic Messages API via `@anthropic-ai/sdk` (all generation: SD/MD posts + graphics, threads, photo/Sealed captions, rotation captions)
- **External APIs called from the browser only**: none (Canva links were removed 2 Oct 2026).
- **Deploy target**: Railway (auto-deploys on push to `main`).

## Repo layout

```
.
├── server.js          # Express app + all API routes
├── rotation.js        # Picture rotation: pool, order, caption lint, hourly job (wired in server.js)
├── prompts.js         # Prompts for the post generator + thread generator (carried over from Make)
├── visuals/           # Finished picture sets per brand (+ tools/); sources/ and PNGs are git-ignored
├── package.json
├── public/
│   └── index.html     # Entire dashboard UI (HTML + CSS + JS in one file) — both brands
├── SEALED_BRIEF.md    # Sealed brand brief — the ONLY input to Sealed caption generation (read per request)
├── env.example        # Template for .env (note: no leading dot — see gotchas)
├── gitignore          # Note: no leading dot — see gotchas
└── README.md
```

There are no tests, no lint config, no TypeScript, and no build pipeline. Edits to `public/index.html` are picked up on next page load; edits to `server.js` need a restart (or `npm run dev` for nodemon).

**Puppeteer / graphics rendering**: `POST /api/graphic/render` uses `puppeteer` (bundled Chromium) to screenshot Claude-designed HTML into 1080×1350 PNGs. `nixpacks.toml` installs Chromium's shared-library `aptPkgs` on Railway and pins `PUPPETEER_CACHE_DIR=/app/.cache/puppeteer` so the Chrome downloaded at `npm install` is found at runtime. The renderer waits on `domcontentloaded` + `document.fonts.ready`/images (hard-capped) — never `networkidle0`, which a stalled font request can hang. Screenshots come back as `Uint8Array` in Puppeteer v24 — wrap in `Buffer.from()` before `res.send()` or Express JSON-serializes them.

## Build / run commands

```bash
npm install
npm run dev      # nodemon server.js — auto-restart on changes
npm start        # node server.js — production
```

Default port is `3000` (override with `PORT`). Static files are served from `/public`; an Express catch-all (`app.get('*')`) returns `index.html` so SPA-style routing works.

## HTTP API

All routes live in `server.js`:

| Method | Route               | Purpose                                                                      |
|--------|---------------------|------------------------------------------------------------------------------|
| POST   | `/api/login`        | Body `{ password }`. Checks against `DASHBOARD_PASSWORD`; on success sets a 1-year HttpOnly `sd_auth` cookie. All other `/api/*` routes (except `GET /api/graphic/:row.png`, which Buffer fetches cookie-less) return 401 without that cookie. If `DASHBOARD_PASSWORD` is unset, auth is disabled entirely. |
| GET    | `/api/posts`        | Read rows `A2:T` from the `Posts` sheet, return newest-first as JSON         |
| PATCH  | `/api/posts/:row`   | Per-field cell update via `batchUpdate` — body is `{ fieldName: value, ... }` where `fieldName` must be a key in the `COL` map |
| POST   | `/api/posts/generate` | Body `{ note, image?: url, pic?: bool }`. The dashboard's **New post** card (replaced Telegram → Make scenario `9160932`). Claude (`GEN_MODEL`, default `claude-sonnet-4-6`, temp 0.4, 11-field json_schema, prompt in `prompts.js`) reads the live brief + optional picture and writes captions + `graphic_html`; the row is appended to `Posts` as `Pending Review` (`USER_ENTERED`, London time). The note may carry the old markers `#proof #strat #product #edu #commentary #bts` (the pillar picker adds them) and `#pic` (= `pic:true`: frame the picture inside the graphic). The picture is a permanent `/images/cache` URL, so graphics no longer lose their image. |
| POST   | `/api/threads/generate` | Body `{ topic, pillar, count }`. Claude (`GEN_MODEL`, temp 0.85, prompt in `prompts.js`; was Make scenario `9416235`) + live brief returns a Threads chain; server parses/normalizes to `{ pillar, topic_tag, hook, posts[], cta, total_posts }`. 400 if `topic` empty; 500 if `ANTHROPIC_API_KEY` unset; 502 on parse failure. |
| POST   | `/api/graphic/render` | Body `{ html }` — a full self-contained HTML document designed at 1080×1350. Renders it in headless Chromium (Puppeteer) and returns a pixel-exact **1080×1350 PNG** (`image/png`). 400 if `html` empty; 502 on render failure. Puppeteer is `require()`d lazily so a Chromium hiccup can't take down the rest of the app. Reuses one browser across requests. |
| GET    | `/api/graphic/:row.png` | Renders the **saved** `graphic_html` for a post row to a 1080×1350 PNG at a stable URL (reads column U from the sheet). Exists so Buffer can fetch the graphic by link. 404 if the row has no graphic. |
| GET    | `/api/insights`     | Live 30-day engagement rollup from Buffer's GraphQL API (per-channel totals, aggregate metrics, top/weakest posts by views) for the dashboard's Insights panel. Needs `BUFFER_TOKEN`; org id is hardcoded (`BUFFER_ORG_ID`). Read-only. |
| GET    | `/api/channels`     | The `BRANDS` map with channel ids reduced to booleans — the UI builds its send buttons from this (unconnected channel ⇒ button disabled). |
| POST   | `/api/buffer/send/:row` | Sends a reviewed SD/MD post to Buffer. Body `{ channels?: ['instagram','threads','tiktok'], mode?: 'now'|'queue' }`. Every platform is routed by the row's brand via `BRANDS` in `server.js`. Graphic attached by URL (`/api/graphic/:row.png`; **`.jpg` for TikTok** — TikTok photo posts reject PNG). Instagram posts carry `metadata.instagram.link` = the brand's Shop Grid URL. TikTok title = headline. Needs `BUFFER_TOKEN`. Returns per-channel `{ok,id}`/`{ok:false,error}`. |
| GET    | `/api/graphic/:row.jpg` | Same as the `.png` route, JPEG-encoded (q92). Unauthenticated like `.png`. |
| POST   | `/api/upload` (alias `/api/sealed/upload`) | Body `{ images: [{ data: <base64> }] }` (≤10). Each image is stored in the durable image cache as **JPEG** (PNG re-encoded through Chromium — no native image deps) and returned as a public `/images/cache/<sha1>.jpg` URL. The browser already downsizes to ≤2048px / JPEG before upload. Brand-agnostic — both composers use it. |
| POST   | `/api/sealed/generate` | Body `{ note, angle?, images?: [urls] }`. Claude (`claude-opus-5-5`, official SDK, structured JSON output) reads `SEALED_BRIEF.md` (system, cached) **and the screenshots** and returns `{ hook, ig_caption, tiktok_title, tiktok_caption, threads_text, threads_topic, what_i_see }`. Hashtags are appended server-side (max 5). Needs `ANTHROPIC_API_KEY`. Nothing is saved. |
| POST   | `/api/photo/generate` | Body `{ brand: 'StrategyDynamics'|'MarketDynamics', note, pillar?, images?: [urls] }`. Same model/schema/output shape as the Sealed route but the system prompt is the **StrategyDynamics brief read live from `Brief!A1:A2`** (10-min cache, `BRIEF.md` fallback) — section 11 of the brief (Image Handling Rules) governs how screenshots are read. IG hashtags capped at 10. |
| GET/POST/PATCH | `/api/sealed/posts[/:row]`, `/api/photo/posts[/:row]` | Photo-post drafts: Sealed rows in the `Sealed` tab (`SEALED_HEADER`), SD/MD rows in the `Photos` tab (`PHOTO_HEADER` = Sealed columns + `brand` after `created_at`). Both tabs auto-create. One generic implementation (`mountStore()` in `server.js`); PATCH only accepts the `PHOTO_EDITABLE` fields present in that tab. |
| POST   | `/api/sealed/send/:row`, `/api/photo/send/:row` | Body `{ channels?, mode? }`. Posts the SAVED row to Buffer, routed by the row's brand via `BRANDS` (Sealed tab ⇒ Sealed; Photos tab ⇒ its `brand` cell): IG = carousel of all screenshots + Shop Grid `link`, TikTok = photo post (title + caption), Threads = first image only + topic tag. Records `sent_<platform>` timestamps, `buffer_ids`, `status=Sent` on the row. |
| GET    | `/api/rotation`     | Picture rotation status: which brands are live, what each channel posts next (a dry run, writes nothing), recent `RotationLog` rows. |
| POST   | `/api/rotation/tick` | Runs one rotation pass now (what the hourly job does). Body `{ dry?: true }`. Only posts for brands in `ROTATION_BRANDS`. |
| POST   | `/api/rotation/caption` | Body `{ brand, key: '<set>/<id>', variant?, avoid? }`. Writes one caption for a rotation picture and lints it. Saves nothing. Used by `visuals/tools/captions.js`. |
| POST   | `/api/rotation/story` | Body `{ brand, key: '<set>/<id>', dry? }`. Wraps that rotation picture in a 1080×1920 story frame (blurred backdrop, post centred, "Link in bio" under it), caches it as JPEG and posts it **now** as an Instagram story on the brand's IG (`dry` only renders). Not on a timer. Instagram's API has no link sticker, so none is added. |
| GET    | `*`                 | Serves `public/index.html`                                                   |

**Buffer channel map** — `BRANDS` in `server.js` is the ONE place channel ids live: `{ StrategyDynamics, MarketDynamics, Sealed } × { instagram, threads, tiktok }`, plus each brand's Shop Grid `link`. Empty string = not connected (UI greys it, sends return `{ok:false}` for it). As of 31 Oct 2026: all 9 connected — SD (`strategy_dynamics`/`strategydynamics`), MD (`marketdynamics_app`) and Sealed (`earntheclose`) each have IG + Threads + TikTok.

PATCH safety: unknown field names are silently skipped (see `if (COL[field] === undefined) continue;` in `server.js:111`). Sending only unknown fields returns `{ ok: true }` with no writes.

## Google Sheet contract (`Posts` tab)

The column index map lives in `server.js:29-50` (`COL`). It must stay aligned with the sheet — adding a column anywhere except the end will shift everything and corrupt reads/writes.

| Col | Field            | Notes                                                                 |
|-----|------------------|-----------------------------------------------------------------------|
| A   | timestamp        |                                                                       |
| B   | date             |                                                                       |
| C   | day              |                                                                       |
| D   | pillar           | Content pillar, mapped to short tags in `pillarShort()`               |
| E   | image_url        | Chart screenshot — can expire; UI falls back to "Image expired"       |
| F   | headline         |                                                                       |
| G   | caption          | Server merges G + H into one block on read (see gotcha below)         |
| H   | hashtags         | **Read-only fusion** with caption on GET; PATCH `hashtags` still works|
| I   | x_post           |                                                                       |
| J   | threads_post     |                                                                       |
| K   | status           | `Pending Review` / `Approved` / `Rejected`                            |
| L   | subheading       |                                                                       |
| M   | cta_text         |                                                                       |
| N   | bg_variant       | `'1'` = black template, `'2'` = white template                        |
| O   | canva_url        | (README calls this `canva_design_url`)                                |
| P   | final_image      | (README calls this `final_image_url`)                                 |
| Q   | posted_ig        | ISO timestamp string when marked posted, empty when unmarked          |
| R   | posted_x         | Same                                                                  |
| S   | posted_threads   | Same                                                                  |
| T   | graphic_text     |                                                                       |
| U   | graphic_html     | Full self-contained 1080×1350 HTML artwork (Claude-designed). Rendered to PNG by `POST /api/graphic/render`; dashboard shows a live scaled preview + Download PNG. Empty on posts predating this field. |
| V   | brand            | `StrategyDynamics` or `MarketDynamics` (chosen by the generator). Drives Buffer **Instagram** routing (SD→SD IG profile, MD→MD IG profile). Empty on older posts → treated as StrategyDynamics; editable via the dashboard brand badge. |

`SHEET_NAME` defaults to `Posts` if unset.

## Insights collector (engagement history)

`server.js` runs a background job (1 min after boot, then every 6 h) that snapshots each sent Buffer post's engagement metrics into the **`Insights` tab** of the Posts spreadsheet — **once per post, after the post is 7 days old** (metrics matured; append-only, no updates). State lives entirely in the sheet: the window is (newest logged `sent_at`, now−7d], so missed runs self-heal and restarts can't duplicate rows. Tab + header row are auto-created if missing. Any error is logged and skipped — the collector can never affect posting or the rest of the app. Columns: `pulled_at, sent_at, channel, post_id, text (first 180 chars), views (views|impressions), reach, reactions, comments, shares (shares+reposts+quotes), saves, follows, eng_rate, clicks, brand, rotation_key, caption_version`. The last three were appended 13 Nov 2026 (blank on older rows): `brand` comes from the post's Buffer channel via `BRANDS`; `rotation_key` (`<set>/<id>`) and `caption_version` are filled for picture-rotation posts by matching `post_id` to `RotationLog.buffer_id`, so engagement can be compared per picture and per caption version. The collector pages through Buffer's sent posts (up to 800) because the rotation adds 9 posts a day.

The purpose is a permanent engagement history for periodically distilling "what's working" guidance into the brand brief (human-in-the-loop — the brief is never auto-edited). Note: `eng_rate` units are inconsistent across services in Buffer's API (Instagram returns a fraction, X/Threads a percentage) — compare within a channel, not across. `comments` has known self-reply inflation on Threads chains subtracted (`realComments()` — Buffer counts our own chain posts as comments); rows logged before 9 Jul 2026 afternoon hold the raw value.

## Picture rotation (evergreen posting, all three brands)

Added 13 Nov 2026. `rotation.js` (logic + hourly job; `server.js` only wires it in) posts the finished picture sets on a loop, hands-off. Buffer has no repeat feature and a queued post publishes once, so the app feeds Buffer one day at a time.

- **Pool** = every folder `visuals/<brand lowercased>/<set>/` holding `manifest.json` + `NN-slug.jpg` (made by `visuals/tools/make_posts.py`; workflow in `visuals/WORKFLOW.md`). Adding a set or a brand is: commit the folder, push. A post is keyed `<set>/<id>`. JPG only.
- **Schedule**: one picture per channel per day, seven days a week, at fixed UK times (`TIMES` in `rotation.js`: IG 12:00, Threads 18:30, TikTok 19:00) via Buffer `customScheduled`, so the channels' paused weekend queue slots don't matter. Scheduled 2–26 h ahead, so only one day ever sits in Buffer.
- **Order**: least-recently-posted picture first; ties follow a stride through the manifest (keeps related pictures apart). The three channels run a third of a cycle apart, so one picture never lands on two accounts the same day. New pictures jump the queue.
- **Captions renew each cycle.** `Rotation` tab = one row per caption version (`Ready` / `Hold` / `Rejected`). A channel uses the lowest version it hasn't posted for that picture. When a picture runs out, the job writes a new one (same model/brief as the composers, picture attached) and **lints it before it can post**: the only digits allowed are those in the picture's manifest entry plus `ALLOWED NUMBERS` in `visuals/<brand>/caption-rules.md`; banned words, stale words ("today", "now live"), em dashes, lengths, hashtag count. A failed caption is stored `Rejected` with the reason, retried once, then that picture keeps cycling its existing captions. Keep the lint: like the Threads auto-poster guard, a prompt rule alone does not stop a bad generation. Set a row to `Hold` to pull a caption.
- **`captions.json`** beside a manifest holds human-reviewed captions; they are imported as the first version (`source = reviewed`). Each carries the `hash` of its manifest entry (headline, sub, shows, angle, facts). If a picture is re-rendered with different wording or numbers the hash changes and old captions are ignored automatically. `node visuals/tools/captions.js generate|check <Brand>`.
- **`RotationLog` tab** = one row per scheduled post and is the cycle position; nothing is kept in memory. The row is written before the Buffer call, so a crash skips a slot rather than double-posting. A Buffer rejection is recorded in `error` and retried on later passes (max 3 per slot).
- **Alerts and publish check** (13 Nov 2026): Buffer accepting a post is not the post going out. Each hourly pass asks Buffer about slots that are past due and writes `sent` / `failed: …` / `late: …` into the log's `status` column. Anything but `sent`, a Buffer refusal at scheduling, a channel with no usable caption, or a failed hourly run posts one message to the private Discord error channel (`ALERT_WEBHOOK_URL`; same message at most once per 12 h). Unset ⇒ alerts are skipped, nothing else changes.
- **Switch**: env `ROTATION_BRANDS` (comma-separated `BRANDS` keys). Unset ⇒ no timer, no posts, no sheet writes; `GET /api/rotation` still previews. Removing a brand from it pauses that brand next hour.
- **Instagram stories** (12 Dec 2026): one a day per brand on its Instagram channel at `STORY_TIMES` in `rotation.js` (MD 07:30, Sealed 17:30, SD 20:30 UK), logged as platform `story`. Same pool, own cycle half a lap from the feed; the 9:16 frame is made by `storyUrl()` (cover only, "Link in bio", no caption, no link sticker). Same publish check and alerts as feed posts. Remove a brand from `STORY_TIMES` to stop its stories.
- **Carousels** (Dec 2026): a spec post with `slides` (see `make_posts.py`) renders `<id>-<slug>-s2.jpg …` and lists them under the cover's manifest entry. The rotation posts cover + slides together on Instagram (max 10) and TikTok, the cover alone on Threads; the caption prompt describes every slide and the lint allows digits from the slides. A carousel with a missing slide file is skipped. Slides are part of the caption hash only for carousels, so single pictures kept their hashes.
- TikTok takes the 1080×1350 JPG as a photo post through this same Buffer path (confirmed by sent posts on the MarketDynamics and Sealed TikTok channels, Oct–Nov 2026). No second size is needed.

## Brand brief — source of truth

The AI brand brief that drives ALL generated content lives in the `Brief` tab of the Posts spreadsheet, **split across `A1` + `A2`** (a single cell caps at 50k chars; the brief outgrew it). The post generator, thread generator and photo composer read those cells (10-min cache) — the cells are what the AI obeys. The split point is the `## 2.4 StrategyDynamics App` heading (moved there on 12 Dec 2026 with brief 1.9, when the split at `# 6. Content Pillars` would have put A1 at ~49k of the 50k cap; A1 is ~30k and A2 ~41k now); `A1 + A2` concatenated (no separator) must equal `BRIEF.md` byte-for-byte.

**Threads auto-poster: decommissioned 21 Nov 2026.** Make scenario `9482193` had been switched off since mid-Aug; the dashboard's Auto Threads tab, `GET /api/threadlog` and the `AUTOPOSTER_PROMPT.md` mirror were removed. `Brief!A3` (its old prompt) and the `ThreadLog` tab are left in the sheet, unused.

**`BRIEF.md` is the exact, git-versioned mirror of those cells.** Workflow for changing it: edit the file, commit, then push the ENTIRE file content into the cell (full overwrite, `valueInputOption:"RAW"`) and read it back to confirm it round-trips identically. The proven push method is a `googleapis` script run under `railway run --service Auto_Social` (the service account has edit access; the repo has no local `.env`). Never edit the cells without updating the mirror file (and vice versa) or they drift. `StrategyDynamics- Marketing_Brief.docx` is the original seed document and is STALE — do not treat it as current.

## Make.com (retired 21 Nov 2026)

Nothing runs in Make any more. Scenarios `9160932` (Content Generation, Telegram-triggered) and `9416235` (Thread Generator webhook) were deactivated once their prompts moved into `prompts.js`; `9482193` (Threads auto-poster) was already off. They stay in Make, inactive, for reference only. The Telegram bot is no longer used. The `Posts` column map (`COL`) is now read and written only by this app.

## Environment variables

Defined in `env.example`. All are required for full functionality:

| Var                             | Required by                              |
|---------------------------------|------------------------------------------|
| `GOOGLE_SERVICE_ACCOUNT_EMAIL`  | All `/api/posts*` routes                 |
| `GOOGLE_PRIVATE_KEY`            | Same — `\n` literals are unescaped at runtime |
| `SPREADSHEET_ID`                | Same                                     |
| `SHEET_NAME`                    | Optional, defaults to `Posts`            |
| `CANVA_CLIENT_ID`               | Listed in env.example but **unused** server-side |
| `CANVA_CLIENT_SECRET`           | Same — unused                            |
| `CANVA_ACCESS_TOKEN`            | Same — unused                            |
| `CANVA_TEMPLATE_BLACK`          | Unused server-side; templates are hardcoded in `public/index.html:401-402` |
| `CANVA_TEMPLATE_WHITE`          | Same                                     |
| `BUFFER_TOKEN`                  | `POST /api/buffer/send/:row`. Buffer public API token (Bearer) for posting to IG/X/Threads via Buffer's GraphQL API (`https://api.buffer.com`). Unset ⇒ that route 500s. |
| `PUBLIC_BASE_URL`              | Optional. Base URL Buffer uses to fetch the graphic image; defaults to the request's own `protocol://host` (correct on Railway). |
| `DASHBOARD_PASSWORD`           | Single shared password for the dashboard (see `POST /api/login`). Unset ⇒ auth disabled (local dev convenience). |
| `ANTHROPIC_API_KEY`            | All generation: `/api/posts/generate`, `/api/threads/generate`, `/api/sealed/generate`, `/api/photo/generate`, rotation captions. Unset ⇒ those routes 500 with a clear message; everything else unaffected. |
| `GEN_MODEL`                    | Optional. Model for the post + thread generators; defaults to `claude-sonnet-4-6` (what the Make scenarios used). |
| `ROTATION_BRANDS`              | Picture rotation switch: comma-separated brands to post for (`StrategyDynamics,MarketDynamics,Sealed`). Unset ⇒ rotation fully off. |
| `ALERT_WEBHOOK_URL`            | Optional. Discord webhook for the private error channel; the picture rotation posts failures there. Unset ⇒ no alerts. Never commit the URL. |
| `IMG_CACHE_DIR`                | Optional, defaults to `/data/img-cache` (Railway volume). Holds mirrored graphic images AND Sealed screenshot uploads. |
| `PORT`                          | Optional, defaults to `3000`             |

The service account must have edit access to the spreadsheet — share the sheet with `GOOGLE_SERVICE_ACCOUNT_EMAIL` explicitly.

## Photo-post composers (no graphic engine)

**Sealed** posts are **screenshots + captions**, nothing designed. UI flow: drop 1–10 screenshots → one-line note → pick an angle (`hook` / `honest` / `founder` / `pact` / `feature`) → Generate → three editable platform blocks (Instagram, TikTok title+caption, Threads text+topic) with char counters and on/off switches → Save draft / Send to Buffer (queue or now). History tab lists the `Sealed` tab rows; tapping one reloads it into the composer for re-edit/resend. `SEALED_BRIEF.md` is the entire brand knowledge — edit it to change voice, price wording, hashtag rules, banned words. It's read from disk per request (mtime-cached), so a redeploy is enough; no sheet involved. Keep "no free tier / £3.99 / 7-day trial" wording exact.

**StrategyDynamics "Photo post" pane (added 27 Oct 2026)** is the same composer for SD/MD: a brand toggle (StrategyDynamics / MarketDynamics) replaces the fixed brand, the six content pillars replace the angles (MarketDynamics swaps in its own app-focused pillars — Product / Key Feature / Daily Read / Build Story, values `App: …`, via `brandAngles` in the composer config; `/api/photo/generate` expands them into a section-2.3 instruction), captions come from the SD brief via `POST /api/photo/generate`, drafts live in the `Photos` tab, and history sits under the composer in the same pane. It exists because the New post generator always builds a designed graphic — this is the way to post a raw screenshot/photo with a caption on the SD side.

**Frontend architecture**: both composers are instances of the `Composer(cfg)` factory in `public/index.html` (`C.s` = Sealed, `C.p` = SD photo). It renders its own markup into `#composer-<ns>` with every DOM id namespaced `<ns>-<field>` (e.g. `s-ig_caption`, `p-ig_caption`), and inline handlers call `C['<ns>'].method()`. The paste-to-upload listener targets whichever composer is on screen. Change the composer once and both brands get it.

**"Use screenshots when writing captions" switch** (both composers, default on): off ⇒ the generate call sends `images: []`, so Claude writes from the brief + note only, while the uploaded screenshots still attach to the Buffer post. A note is required in that mode. Server unchanged — an empty image list already means "write from the note alone".

**Local dev with the real env** (no `.env` in the repo): `railway run --service Auto_Social --environment production -- node -e "process.env.DASHBOARD_PASSWORD='';process.env.IMG_CACHE_DIR='/tmp/imgcache';require('./server.js')"` — note the `--` before `node` (without it `railway run` hangs), and override `DASHBOARD_PASSWORD` to blank so `/api/*` is open locally.

## Conventions

- **No frameworks, no build step.** When in doubt, write more vanilla JS rather than introducing tooling.
- **One file per layer**: all server logic in `server.js`, all UI in `public/index.html` (HTML + CSS + JS inline). Don't split unless asked.
- **Section dividers** in `server.js` use box-drawing comments (`// ─── Section ───`). Match the style if adding routes.
- **DOM IDs** in the frontend follow `f-<field>-<rowIndex>` for SD inputs (e.g. `f-caption-42`) and `cc-<field>-<rowIndex>` for character counters; photo-composer fields are `<ns>-<field>` (`s-` Sealed, `p-` SD photo; state in `C[ns]`). `renderCard()` is the source of truth for SD cards.
- **Theming**: all colours are CSS tokens on `:root`, overridden by `body[data-brand="Sealed"]` (lime `#C8F04A`, Archivo display font). `setBrand()` flips `data-brand`, the visible view, the sub-nav and the theme-color meta. Don't hardcode colours in components.
- **PATCH-on-edit** for individual toggles (variant select, posted toggles); explicit Save button for text fields. Don't auto-save text inputs on blur — that's intentional.
- **Newest first**: `GET /api/posts` does `.reverse()` before returning so the latest sheet row shows up top.

## Gotchas

- **`gitignore` is missing its leading dot** (`gitignore`, not `.gitignore`). Git is not ignoring `node_modules/`, `.env`, etc. Rename when convenient, but coordinate with whoever owns the working tree first.
- **`env.example` is also missing its leading dot.** The README references `.env.example`. Both work as docs, but tools that expect the dotfile name won't find it.
- **Canva is gone.** The auto-graphic engine (Claude designs a bespoke 1080×1350 HTML artwork per post, column U `graphic_html`, live preview + Download PNG via `POST /api/graphic/render`) replaced it; the 2 Oct 2026 UI rewrite removed the last dead `CANVA_*` code. The README's "Canva Autofill API" claim was always false.
- **TikTok photo posts need JPEG.** Both image paths (`/api/graphic/:row.jpg` for SD, JPEG re-encode on Sealed upload) exist for this reason. Don't send a `.png` URL to a TikTok channel.
- **Buffer Shop Grid** = Buffer's link-in-bio page; each IG post's `metadata.instagram.link` is the URL that post tile opens. The grid page itself is set up once in desktop Buffer (Sean's side).
- **The `hashtags` column is merged into `caption` on read.** `GET /api/posts` returns `caption = caption + "\n\n" + hashtags`, and the UI no longer renders a separate hashtags input. If you re-introduce a hashtags field, also unmerge in `server.js:63-68`. PATCH still accepts `hashtags` as a field name and writes to column H.
- **Column map is positional.** Inserting a column mid-sheet (or in the `COL` map without matching the sheet) will silently corrupt every row. Append new columns at the end of both.
- **Catch-all route serves `index.html` for any unmatched GET**, including paths that look like missing API routes. A typo'd API path won't 404 — it'll return the dashboard HTML. Check the response `Content-Type` when debugging.
- **`GOOGLE_PRIVATE_KEY` newline handling**: the value is stored with literal `\n` escapes and unescaped via `.replace(/\\n/g, '\n')` (`server.js:18`). When pasting into Railway, keep the `\n` escapes — don't paste real newlines.
- **Auth is a single shared password** (`DASHBOARD_PASSWORD` + 1-year HttpOnly cookie, added 9 Jul 2026). The frontend wraps `window.fetch` — any `/api/*` 401 pops the login overlay. `GET /api/graphic/:row.png` is deliberately unauthenticated (Buffer fetches it with no cookies), so saved graphics are viewable by anyone who guesses a row number — acceptable, they're published posts anyway. If `DASHBOARD_PASSWORD` is unset (e.g. local dev with no `.env`), everything is open, matching pre-auth behaviour.
