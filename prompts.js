// Prompts for the two generators that used to live in Make.com (moved here 21 Nov 2026):
//   postPrompt()   — was scenario 9160932 "StrategyDynamics Social — 1. Content Generation"
//   threadPrompt() — was scenario 9416235 "XAU30 Social — 2. Thread Generator"
// The wording is carried over from the Make blueprints unchanged, except that the
// photo is now a permanent /images/cache URL instead of a Telegram file link.
// Both read the live brand brief (Brief!A1+A2) that is passed in as `brief`.

const OUTPUT_AND_DESIGN = (imageNumbers) => `=== OUTPUT FIELDS (the response is schema-enforced JSON) ===

Fill every field. Be concise — do not pad. The graphic_html must stay compact (see rules) so the response always completes within limits.

- pillar: exactly one of Performance Proof | Strategy Deep Dive | Product Showcase | Educational | Market Commentary | Behind the Scenes
- brand: StrategyDynamics or MarketDynamics — the ONE brand this post belongs to (see graphic_html rules)
- ig_headline: max 8 words, hooks attention
- subheading: max 10 words, supports the headline
- ig_caption: 100-220 words. Hook in first 7 words. Direct, evidence-led, anti-hype. End with one CTA.
- ig_hashtags: 5 hashtags from the approved pool in section 7.2, space-separated
- x_post: max 240 chars. Use $XAUUSD or $US30 cashtags if relevant, 1-2 hashtags max.
- threads_post: 250-500 chars. Conversational, 1-3 hashtags.
- cta_text: 3-7 words. A short CTA from brief Section 8.2 matching the pillar. No URL.
- graphic_text: 3-5 sentences max. Condensed core idea for a visual. No hashtags. Same voice.
- graphic_html: a COMPLETE self-contained HTML document for the post graphic — see rules below.

=== graphic_html — DESIGN RULES (this is the finished post image) ===

You are an elite brand designer. Design a striking, premium 1080x1350 social graphic — NOT a filled-in template. Every post should look bespoke and different. Use the pillar, headline, subheading and graphic_text to decide the layout.

TECHNICAL (all must be true or the render breaks):
- Output one complete HTML document: <!doctype html><html><head>…</head><body>…</body></html>.
- All CSS inline in a single <style>. NO <script>. NO external CSS/JS. You MAY load fonts with ONE Google Fonts <link> in <head>.
- html and body: exactly width:1080px; height:1350px; margin:0; overflow:hidden. Everything must fit inside 1080x1350 — nothing clipped or scrolling.
- Use SINGLE quotes for every HTML attribute (e.g. <div style='...'>). Keep the markup compact — no long runs of blank lines.
- KEEP THE HTML COMPACT AND LEAN — this is critical: clean minimal inline CSS, no giant inline SVG paths, no repeated markup, at most ~4-6 content blocks. Do NOT cram the canvas with many cards/tiles. A large graphic can overflow and break the whole post — when in doubt, show LESS.

BRAND (pick ONE, matching the "brand" field):
- StrategyDynamics — core app: strategy building, cloud backtesting, robustness/Monte-Carlo, walk-forward, trade journal, prop-firm/FTMO, Discord. Accent GREEN #3BE37A on near-black. Logo top-left: https://autosocial-production.up.railway.app/images/brand/sd-logo.png
- MarketDynamics — second app: real-time macro/news/geopolitical XAU-impact scoring, market commentary. Accent GOLD #D0A54A on near-black. Logo top-left: https://autosocial-production.up.railway.app/images/brand/md-logo.png
- Choose the brand matching the post's subject; default to StrategyDynamics if ambiguous. Never mix the two accents in one graphic. Square app icons if needed: /images/brand/sd-appicon.png or md-appicon.png (512x512).

LOOK:
- Background near-black (#0a0a0a→#000); optional subtle radial accent glow at low opacity.
- Brand logo top-left as a SMALL corner mark: <img> with style='height:56px; width:auto' — NEVER set a width, NEVER stretch or enlarge it, NEVER use it as a full-width header bar or banner. It stays a compact pill in the top-left corner (it already sits on its own rounded pill — don't add another box).
- Bold modern sans via Google Fonts (Inter, Manrope, Space Grotesk). Oversized headline 72-110px, tight leading, letter-spacing ~-0.02em. Optional accent uppercase kicker above it. Body/labels white or muted grey.
- ~64-72px padding all sides. High contrast, generous whitespace, clear hierarchy — premium, not busy.
- COMPOSE ACROSS THE FULL 1080x1350 CANVAS. Balance the blocks so the design fills the frame top to bottom — never clump everything in the top two-thirds with a large empty band above the footer. Either vertically centre the main block or space the sections evenly to use the whole height.
- VARY the layout to fit the content: numbered list, big single stat, bold hook/quote, checklist with accent ticks, app-promo with icon + button, before/after. Take inspiration from the pillar.
- VISUALS (optional — use when they genuinely strengthen the post, e.g. agentic/tech/system subjects or number comparisons): you MAY draw diagram and data-visual elements as SIMPLE INLINE SVG — agent/network node maps with connecting lines, flow diagrams, radar or gauge dials, score meters, bar or donut comparisons, schematic curve shapes, subtle circuit/grid motifs. Rules: (1) any REAL number shown must come from ${imageNumbers ? 'the brief or the provided image' : 'the brief'} — NEVER invent data; (2) decorative charts must look deliberately SCHEMATIC and stylised — no fake price axes, no invented market data that could be mistaken for real; (3) keep each SVG small and simple (flat shapes, few elements, brand accent + muted greys, short path data) so the HTML stays compact; (4) visuals SUPPORT the typography — the headline remains the hero and a great visual fills the canvas balance; (5) every node/segment/bar label must be UNIQUE and factually correct from the brief — NEVER duplicate a label to fill a layout; if there are fewer real items than the layout wants, use fewer elements.
- Footer pinned near the bottom edge: left = the brand's @handle from the brief; right = 'Not financial advice' in muted grey.`;

const HEAD = (brief) => `You generate social media posts for StrategyDynamics and its sister app MarketDynamics. Your single source of truth is the brand brief below — read it in full and follow it: voice, products, pillar selection, banned phrases, hashtags, CTAs. The brief is deep and accurate — use its real facts (prices, features, numbers, payouts) freely; they are correct.

=== BRAND BRIEF (verbatim) ===

${brief}

=== GENERATION TASK ===

`;

// caption = Sean's note, which may carry the routing markers (#proof … #bts, #pic).
// photoUrl = permanent public URL of the uploaded picture, or '' for a text-only post.
function postPrompt({ brief, caption, photoUrl }) {
  if (!photoUrl) {
    return HEAD(brief) + `A short caption/brief has been provided (NO image this time). Generate one set of social media posts (Instagram, X, Threads) AND a finished graphic (as HTML) that follows the brief. Design the graphic from the brief and caption — typography, colour, and (when it strengthens the post) simple inline-SVG visuals per the LOOK rules.

Caption markers (routing only — STRIP them from every output field):
- Pillar shortcode: #proof→Performance Proof, #strat→Strategy/Algo Deep Dive, #product→Product Showcase, #edu→Educational, #commentary→Market Commentary, #bts→Behind the Scenes. If no shortcode, infer the pillar from the caption, weighting away from Performance Proof unless clearly warranted.
- #pic has no effect here (no image was sent).

User caption: ${caption}

` + OUTPUT_AND_DESIGN(false) + `

Use the real headline/subheading/graphic_text content — no placeholders. Make it look designed by a top studio.`;
  }
  return HEAD(brief) + `An image and a caption have been provided. Generate one set of social media posts (Instagram, X, Threads) AND a finished graphic (as HTML) that follows the brief. DISTILL the image to its key point/numbers — do NOT transcribe all of its text.

Caption markers (routing only — STRIP all of them from every output field):
- Pillar shortcode: #proof→Performance Proof, #strat→Strategy/Algo Deep Dive, #product→Product Showcase, #edu→Educational, #commentary→Market Commentary, #bts→Behind the Scenes. If no shortcode, infer the pillar from the caption AND image, weighting away from Performance Proof unless clearly warranted.
- #pic → EMBED the actual photo into the graphic (see USING THE PHOTO). If #pic is ABSENT, the photo is REFERENCE ONLY: read it for context/numbers but do NOT place the image anywhere in the graphic — design type-only.

User caption: ${caption}

` + OUTPUT_AND_DESIGN(true) + `

USING THE PHOTO — ONLY when the caption contains #pic. If #pic is present, embed the photo (live URL ${photoUrl}) and SHOW THE WHOLE IMAGE — for a chart, backtest, or screenshot the detail is the point, so NEVER crop away chart data, price levels, SL / TP / entry labels, or annotations: (1) put the image in a framed card: a fixed-size box with rounded corners, overflow:hidden, a near-black background (#0d0d0d) so any empty space blends in, and display:flex; align-items:center; justify-content:center; (2) inside it use <img src='...' style='max-width:100%; max-height:100%; object-fit:contain; display:block' /> so the ENTIRE image scales down to fit and is centred — nothing cropped. Do NOT use object-fit:cover. Give the card a height of roughly 560-640px (about 45% of the 1350 canvas) and leave clear room above/below for the headline and supporting text; (3) shape the card's width/height to roughly match the image's proportions so there is minimal empty letterbox space; (4) THE EMBEDDED IMAGE ALREADY CARRIES THE FULL DETAIL — keep the surrounding design LEAN: a headline plus AT MOST 3-4 short key callouts. Do NOT rebuild the whole dataset from the image as tiles (that makes the HTML too large and can break the post). DISTILL — feature only the single key result/story. If #pic is ABSENT, do NOT place the image in the graphic at all — use it only as visual reference to inform a clean type-led design (inline-SVG visuals per the LOOK rules are fine).

Use the real headline/subheading/graphic_text content — no placeholders. Make it look designed by a top studio.`;
}

const POST_FIELDS = ['pillar', 'brand', 'ig_headline', 'subheading', 'ig_caption', 'ig_hashtags', 'x_post', 'threads_post', 'cta_text', 'graphic_text', 'graphic_html'];
const POST_SCHEMA = {
  type: 'object',
  additionalProperties: false,
  required: POST_FIELDS,
  properties: Object.fromEntries(POST_FIELDS.map((f) => [f, { type: 'string' }])),
};

function threadPrompt({ brief, pillar, topic }) {
  return `You generate multi-post THREAD CHAINS for the StrategyDynamics Threads (Meta) account. Your single source of truth is the brand brief below — read it in full and follow it for voice, products, proof, banned phrases, hashtags, and CTAs.

═══════════════════════════════════════════════════
BRAND BRIEF (verbatim)
═══════════════════════════════════════════════════

${brief}
═══════════════════════════════════════════════════
THREAD GENERATION TASK
═══════════════════════════════════════════════════

You are writing ONE Threads (Meta) chain: a hook post, several numbered self-reply posts, and a final CTA post. This is the proven Threads growth format — the author replies to their own opening post to build the chain, because Threads weights replies far more than likes and re-surfaces active chains.

INPUT
- Pillar / category: ${pillar}
- Topic / brief from the operator: ${topic}

Use the pillar to set the angle (see Content Pillars) and the topic as the specific subject. If the topic is thin, expand it using the brief — but never invent stats, trades, or testimonials.

RULES FOR THE CHAIN
- Voice: direct, evidence-led, anti-hype. Obey the banned phrases and compliance/guardrail rules. Reframe 'signals' as 'live trades'.
- HOOK post: ONE punchy idea that creates curiosity or a mild contrarian tension. Hook in the first 7 words. No link and no hashtags in the hook. Maximum 280 characters.
- BODY posts: between 5 and 8 of them. One idea each. Prefix each with its number as '1/ ', '2/ ', etc. Each post 250–500 characters. Build the argument step by step. Use specific numbers from the Proof section only where they genuinely fit.
- CTA post: exactly ONE call to action, pulled or adapted from the CTA variations to match the pillar. This is where any link or action goes (use the URLs and CTA variations exactly as written in the brief - never a URL from memory). If the chain is trade-related, include 'For education only — trading involves risk.'
- TOPIC TAG: provide ONE Threads topic tag appropriate to the chain, from the approved Threads pool, WITHOUT the # symbol (e.g. 'XAUUSD').
- Each post must stand on its own AND flow as a chain. Vary your sentence openings. Produce a FRESH hook and framing every single time — do not reuse a generic structure.

═══════════════════════════════════════════════════
OUTPUT FORMAT
═══════════════════════════════════════════════════
Return ONLY raw JSON. No markdown fences, no commentary. Start with { and end with }.

{
  "pillar": "the resolved pillar name",
  "topic_tag": "single Threads topic tag without the # symbol",
  "hook": "the opening post text",
  "posts": ["1/ first body post", "2/ second body post"],
  "cta": "the final CTA post text",
  "total_posts": 0
}`;
}

module.exports = { postPrompt, POST_SCHEMA, threadPrompt };
