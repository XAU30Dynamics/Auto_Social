# Builds posts-dec26.json (MarketDynamics Dec 2026 set) from Sean's screenshots in sources/dec26/.
#   python3 visuals/marketdynamics/build_dec26.py visuals/marketdynamics/posts-dec26.json
#   python3 visuals/tools/make_posts.py visuals/marketdynamics/posts-dec26.json
import json,sys
S=lambda n:n if isinstance(n,str) else f"dec26/IMG_{n}.PNG"
DAY="A real screen from the app, an example captured on one day, not the current market"
PAT="A past example on gold, drawn by the app's own chart, not the current market"
PRICE="Gold Monthly is £16.99/month, cancel anytime. On iPhone and iPad"
GOLD,RED,TEAL,BLU,VIO,AMB="#EBC75E","#FF9A9A","#5EEAD4","#8EC2FF","#C4B5FD","#FDB37A"
PS,ED="Product Showcase","Educational Principles"
def part(n,crop,label=None,col=None,h=None):
    d={"src":S(n),"crop":crop}
    if label:d["label"]=label
    if col:d["labelColor"]=col
    if h:d["h"]=h
    return d
def vis(n,crop,x,y,w,**k):
    d={"src":S(n),"crop":crop,"x":x,"y":y,"w":w};d.update(k);return d
K=2868/1320
BOT=1100
def fitp(parts,y,bottom=BOT,maxw=952):
    r=sum((p["crop"][3]-p["crop"][1])/(p["crop"][2]-p["crop"][0]) for p in parts)
    w=min(maxw,(bottom-y)/(K*r))
    return {"x":round((1080-w)/2),"y":y,"w":round(w),"parts":parts}
def fb(n,crop):  # full bleed: crop height ~0.575 x crop width of the source
    return [vis(n,crop,0,0,1080,h=1350,r=0,flat=True)]
def row(parts,y,h,gap=24):
    return {"x":64,"y":y,"w":952,"h":h,"dir":"row","gap":gap,"parts":parts}
posts=[]
def post(slug,feature,pillar,wash,kicker,headline,shows,angle,facts,base=DAY,**k):
    p={"id":f"{len(posts)+1:02d}","slug":slug,"feature":feature,"pillar":pillar,"wash":wash,"kicker":kicker,"headline":headline}
    p.update(k);p.setdefault("bottomScrim",150);p.setdefault("callouts",[])
    p["shows"]=shows;p["angle"]=angle;p["facts"]=[base]+facts;posts.append(p)
TXT=dict(headSize=104,textY=300,bottomScrim=0)

# ── Text only ──
post("text-your-call","Areas of interest",ED,"gold","How it works",
 "We mark the areas.|*You make the call.",
 "A statement card with no screenshot: we mark the areas, you make the call, over a huge faint XAU.",
 "MarketDynamics gives context and areas of interest on gold. The trader applies their own entry method; the app never gives a buy or sell call.",
 ["The app marks areas of interest and explains why. It does not give buy or sell calls","Your own entry method decides the trade"],base=PRICE,
 sub="Zones, levels, patterns and the reasons behind them. Your own method decides the trade.",
 ghost=[{"text":"XAU","x":250,"y":600,"size":440}],cta="Get the Read",**TXT)
post("text-not-charts-alone","Drivers",ED,"blue","Drivers",
 "Gold doesn't move|*on charts alone.",
 "A statement card with no screenshot: gold doesn't move on charts alone, over a huge faint percent sign.",
 "Gold answers to real yields, the dollar, positioning and risk mood as much as to its chart. The Drivers tab weighs them.",
 ["Drivers covers the regime, the macro backdrop (real yields, the dollar, inflation expectations, oil) and positioning (COT)","Each driver is marked supportive or a headwind for gold"],base=PRICE,
 sub="Real yields, the dollar, positioning, risk mood. The Drivers tab weighs each one for gold.",
 ghost=[{"text":"%","x":560,"y":520,"size":760}],cta="Check the drivers",**TXT)
post("text-20-patterns","Pattern detection",PS,"violet","Technicals",
 "20 patterns.|*Drawn for you.",
 "A statement card with no screenshot: 20 patterns drawn for you, over a huge faint 20.",
 "The app finds and draws chart patterns on gold for you, and marks each one forming, possible or confirmed.",
 ["The app detects 20 chart patterns: triangles, wedges, rectangles, flags and pennants, double and triple tops and bottoms, head and shoulders, four harmonics, trendline breaks","Each is marked forming, possible or confirmed, on H4 and H1"],base=PRICE,
 sub="Triangles, wedges, flags, double tops, head and shoulders, harmonics. Marked forming, possible or confirmed.",
 ghost=[{"text":"20","x":420,"y":560,"size":620}],cta="Spot patterns",**TXT)
post("text-no-zone","Trade ideas",ED,"amber","Discipline",
 "No zone in reach?|*No trade idea.",
 "A statement card with no screenshot: no zone in reach, no trade idea, over a huge faint zero.",
 "When no zone has enough confluence, the app says so instead of forcing an idea. Sitting out is part of a plan.",
 ["When no zone near price has enough confluence, the trade idea reads None in reach","When price is already too close to a zone, it is shown as a level for the day, not a trade"],base=PRICE,
 sub="When nothing near price has enough confluence, the app says so. It never forces one.",
 ghost=[{"text":"0","x":600,"y":480,"size":820}],cta="See the zones",**TXT)

# ── Full bleed ──
post("bleed-two-patterns","Pattern detection",PS,"violet","Technicals · H4",
 "Two patterns.|*One chart.",
 "Full-bleed H4 gold chart: a rising wedge confirmed and a double bottom possible, both drawn on the candles with the buy zone and levels.",
 "Patterns overlap in real markets. The app draws each one and marks how far along it is.",
 ["Rising wedge on H4: confirmed","Double bottom on H4: possible","Drawn on a 2 week H4 view, with the buy zone marked"],base=PAT,
 visuals=fb(7946,[.03,.22,.97,.76]),topScrim=540,bottomScrim=330,cta="Spot patterns")
post("bleed-gold-direction","Gold direction",PS,"gold","Drivers · Regime",
 "5 supportive.|*1 headwind.",
 "Full-bleed Gold direction card: real yields, bond prices, oil, inflation expectations and gold vs silver marked supportive, the yield curve a headwind, with the real yields chart open.",
 "Six markets that tend to move gold, each read as supportive or a headwind, so you know which way the backdrop leans.",
 ["Gold direction: 5 supportive, 1 headwind","Supportive: real yields, bond prices, oil, inflation expectations, gold vs silver. Headwind: the yield curve"],
 visuals=fb(7961,[0,.30,1,.875]),topScrim=600,bottomScrim=330,cta="Read the regime")
post("bleed-risk-mood","Risk mood",PS,"violet","Drivers · Regime",
 "Risk-off,|*six to one.",
 "Full-bleed Risk mood card: stocks, credit spreads, the volatility curve, the carry trade, the dollar and markets in lockstep marked risk-off, small caps risk-on, with the dollar chart open.",
 "Risk mood reads seven markets to tell you if investors are reaching for safety, which shapes how gold behaves.",
 ["Risk mood: 6 risk-off, 1 risk-on","The dollar firming: a haven bid, usually a drag on the gold price"],
 visuals=fb(7966,[0,.26,1,.835]),topScrim=580,bottomScrim=330,cta="Read the regime")
post("bleed-flag","Pattern detection",PS,"amber","Technicals · H4",
 "A flag,|*confirmed.",
 "Full-bleed H4 gold chart: a flag drawn and confirmed as price broke above it, with the buy and sell zones and the target line.",
 "The app draws the pattern and marks the moment it confirms, so you can study what a confirmed flag looks like.",
 ["Flag on H4: confirmed"],base=PAT,
 visuals=fb(7640,[.03,.35,.97,.89]),topScrim=470,bottomScrim=330,cta="Spot patterns")

# ── Side by side ──
post("versus-two-patterns","Pattern detection",PS,"violet","Technicals · H1",
 "Same chart.|*Two patterns.",
 "Side by side, the same H1 gold chart twice: a Crab harmonic drawn as forming, and a symmetrical triangle drawn as confirmed.",
 "One chart can hold more than one pattern. Tap a pattern and the app draws it, with its stage.",
 ["Crab on H1: forming","Symmetrical triangle on H1: confirmed"],base=PAT,
 sub="A Crab still forming and a triangle already confirmed, on the same H1 chart.",
 panels=[row([part(7948,[.05,.26,.97,.66]),part(7950,[.05,.39,.97,.80])],480,h=560)],cta="Spot patterns")
post("versus-yields-dollar","Macro drivers",ED,"blue","Drivers · Macro",
 "One helps gold.|*One weighs on it.",
 "Side by side 90 day charts: real yields falling, marked supportive for gold, and the dollar rising, marked a headwind.",
 "Drivers often pull gold in opposite directions on the same day. The app shows both and which one weighs more.",
 ["Real yields 10y: falling, supportive. Falling real yields cut the cost of holding gold","Dollar broad index: rising, a headwind. A firmer dollar makes gold dearer for the rest of the world"],
 sub="Falling real yields help gold. A firmer dollar weighs on it. Same day, both shown.",
 panels=[fitp([part(7941,[.03,.462,.97,.665]),part(7943,[.03,.432,.97,.64])],500)],cta="Check the drivers")
post("versus-triangle-flag","Pattern detection",PS,"amber","Technicals",
 "Triangle.|*Flag.",
 "Side by side gold charts: an ascending triangle confirmed on H1 and a flag confirmed on H4, each drawn on the candles.",
 "Two classic patterns, each drawn and marked confirmed by the app on past gold charts.",
 ["Ascending triangle on H1: confirmed","Flag on H4: confirmed"],base=PAT,
 sub="Two classic shapes, drawn on gold and marked confirmed.",
 panels=[row([part(6907,[.04,.33,.97,.80]),part(7640,[.04,.38,.97,.86])],480,h=560)],cta="Spot patterns")

# ── Big number ──
post("bignum-bias","The Daily Read",PS,"gold","Today",
 "Bullish,|*but only just.",
 "A big 30/100 over the Today screen's three tiles behind the bias: regime bullish, macro bearish, positioning bullish, 2 of 3 agree.",
 "The bias comes with a strength out of 100, so a weak lean never looks like a strong one.",
 ["Bias: bullish, strength 30 out of 100, moderate lean","Behind the bias: regime bullish, macro bearish, positioning bullish, 2 of 3 agree"],
 numbers=[{"text":"30/100","x":52,"y":400,"size":230,"label":"bias strength · moderate lean"}],
 panels=[fitp([part(7939,[.03,.718,.97,.86])],730)],cta="Get the Read")
post("bignum-regime","Market regime",ED,"blue","Drivers · Regime",
 "A new regime|*has to earn it.",
 "A big 45% over the Which regime sheet: deflationary risk-off at 45% leading liquidation at 35%, day 1 of 2 to confirm.",
 "The regime name only changes once a challenger leads two readings in a row, so a one-day swing cannot flip it.",
 ["Deflationary risk-off 45%, leading; liquidation 35%, the confirmed regime","Day 1 of 2 to confirm"],
 numbers=[{"text":"45%","x":52,"y":400,"size":240,"label":"deflationary risk-off · day 1 of 2"}],
 panels=[fitp([part(7940,[.03,.13,.97,.42])],720)],cta="Read the regime")
post("bignum-cot","COT positioning",ED,"teal","Drivers · COT",
 "Who's long gold,|*and how much.",
 "A big +156.5k over the last six months of large speculators' net long in gold, as weekly bars.",
 "The weekly COT report shows how crowded big speculators are in gold. The app reads it for you.",
 ["Large speculators net long +156.5k contracts, 16th percentile of the year","Read as supportive for gold: a few fewer longs than usual, not washed out"],
 numbers=[{"text":"+156.5k","x":52,"y":400,"size":210,"label":"net long · large speculators"}],
 panels=[fitp([part(7945,[.03,.585,.97,.835])],720)],cta="See positioning")
post("bignum-range","Structure",ED,"amber","Technicals · Structure",
 "The day's range,|*already used.",
 "A big 147% over the Levels near price list: the daily pivot, the last close, the H4 EMA 50 and swing low, and the prior day low.",
 "When a day has already moved more than its average range, the app says so, which changes how far you expect more.",
 ["Last close used 147% of the day's average range","Levels near price, each marked support or resistance with its distance in points"],
 numbers=[{"text":"147%","x":52,"y":400,"size":240,"label":"of the day's average range used"}],
 panels=[fitp([part(7957,[.03,.345,.97,.635])],720)],cta="See the levels")

# ── Spliced / classic ──
post("wait","Trade ideas",ED,"amber","Technicals · trade ideas",
 "Some days|*the answer is wait.",
 "Two crops joined: the Sell idea card reading None in reach, and the Buy idea card marked Too close today, telling you to use the zone as a level, not a trade.",
 "The app only shows a trade idea when a zone has enough confluence and price has not already arrived. Otherwise it tells you to wait.",
 ["Sell idea: none in reach, no zone with enough confluence on that side","Buy idea: too close today, price was too close to the zone at 05:30 for the tested rule, so it is a level for the day, not a trade"],
 panels=[fitp([part(7951,[.03,.125,.97,.215]),part(7951,[.03,.235,.97,.315]),part(7951,[.03,.398,.97,.44])],430)],cta="See the zones")
post("structure","Structure",PS,"gold","Technicals · Structure",
 "Every level near price,|*in one list.",
 "The Structure sheet's Levels near price: daily pivot, EMA 50, swing lows, prior day low and pair supports, each with its distance from price, two marked confluence.",
 "Structure lists every level near price and flags where two line up, so you see confluence at a glance.",
 ["Levels near price: daily pivot, H4 EMA 50, H4 swing low, prior day low, pair resistance and supports","Where two levels line up the app marks confluence"],
 headSize=76,panels=[fitp([part(7957,[.03,.31,.97,.75])],420)],cta="See the levels")
post("red-news","Red news",PS,"red","News",
 "Red news,|*on the calendar first.",
 "The News tab's Next red news card and the week's calendar: Core CPI and CPI at 13:30, each with forecast and previous.",
 "The app puts the high-impact releases for gold on one calendar, so a number never catches you mid-trade.",
 ["This week: Core CPI m/m, Core CPI y/y, CPI m/m and CPI y/y, all at 13:30 UK on Thursday","Each shows the forecast and the previous figure"],
 panels=[fitp([part(7952,[.03,.195,.97,.58])],430)],cta="Check the calendar")
post("macro-weighted","Macro for gold",ED,"red","Drivers · Macro",
 "Every driver,|*weighted.",
 "The Macro for gold card: headwind for gold, with real yields (50% of macro) supportive, the dollar (30%) a headwind, inflation expectations (10%) a headwind and oil (10%) supportive.",
 "Not every driver counts the same. The app weights them, so the biggest one gets the biggest say.",
 ["Macro for gold: headwind","Real yields 50% of macro, falling, supportive. Dollar 30%, rising fast, headwind","Inflation expectations 10%, headwind. Oil 10%, supportive"],
 panels=[fitp([part(7941,[.03,.10,.97,.415])],430)],cta="Check the drivers")
post("fed","Rates and the Fed",ED,"blue","Drivers · Macro",
 "The Fed,|*in one line.",
 "The Rates and the Fed card with the Fed funds rate at 4.14% open, its one year step chart rising, marked a headwind for gold.",
 "Each macro line comes with a chart and one sentence on what it means for gold.",
 ["Fed funds rate 4.14%, up 51 bp in six months, marked a headwind","Higher policy rates tend to weigh on gold"],
 panels=[fitp([part(7958,[.03,.285,.97,.58])],430)],cta="Check the drivers")
post("uptrend","Technical picture",PS,"teal","Technicals",
 "The trend,|*in plain English.",
 "Two crops joined: the Technical picture card reading Uptrend with its written explanation, above the H1 chart with the rising wedge and zones drawn.",
 "The app writes out what the trend is doing and why, then shows it on the chart.",
 ["Technical picture: Uptrend","Daily lows were already stepping higher and the daily highs gave way too"],base=PAT,
 panels=[fitp([part(7756,[.03,.222,.97,.355]),part(7756,[.03,.45,.97,.75])],430)],cta="See the chart")
post("bat","Harmonic patterns",PS,"violet","Technicals · H4",
 "A Bat,|*caught forming.",
 "An H4 gold chart with a Bat harmonic drawn as forming, its D point marked, beside a confirmed symmetrical triangle.",
 "Harmonics are hard to spot by eye. The app draws them while they are still forming.",
 ["Bat on H4: forming, with its D point marked","Symmetrical triangle: confirmed"],base=PAT,
 panels=[fitp([part(6906,[.03,.27,.97,.72])],430)],cta="Spot patterns")
post("stress-first","Risk mood",ED,"violet","Drivers · Regime",
 "Where stress|*shows first.",
 "Two crops joined: the volatility curve chart, near-term fear above longer-term, and the credit spreads chart, spreads widening.",
 "Credit and volatility often move before stocks. The app tracks both as part of risk mood.",
 ["Volatility curve edging up: near-term fear above longer-term, stress is front-loaded","Credit spreads widening: lenders getting nervous. Credit often moves before stocks"],
 panels=[fitp([part(7967,[.03,.57,.97,.74]),part(7968,[.03,.512,.97,.705])],430)],cta="Read the regime")
post("gold-silver","Gold direction",ED,"gold","Drivers · Regime",
 "Gold beating silver.|*What it says.",
 "The Gold vs silver row of Gold direction, rising and marked supportive, with its 60 day chart: defensive buying in metals.",
 "When gold beats silver, the buying in metals is defensive. It is one of six reads behind gold direction.",
 ["Gold direction: 5 supportive, 1 headwind","Gold vs silver: rising, supportive","Gold beating silver: defensive buying in metals"],
 panels=[fitp([part(7963,[.03,.345,.97,.385]),part(7963,[.03,.675,.97,.85])],440)],cta="Read the regime")
post("news-read","News",PS,"amber","News",
 "The news,|*read for gold.",
 "A News tab story on central-bank gold buying, marked bullish, with the latest points and a What it means for gold section.",
 "Every story comes with what it means for gold, so you get the why, not just the headline.",
 ["Each story is marked bullish, bearish or mixed for gold","Each has the latest points and a What it means for gold section"],
 panels=[fitp([part(7956,[.03,.355,.97,.86])],430)],cta="Read the news")
post("regimes","Market regime",ED,"teal","Drivers · Regime",
 "Four regimes.|*What each looks like.",
 "The Which regime sheet: risk-on and deflationary risk-off, each with what markets typically do and what it has meant for gold.",
 "Gold behaves differently in each regime. The app shows what each one usually looks like across markets.",
 ["Four regimes: risk-on, deflationary risk-off, inflationary risk-off, liquidation","Deflationary risk-off: historically gold's best backdrop, falling real yields and haven demand"],
 panels=[fitp([part(7940,[.03,.45,.97,.825])],430)],cta="Read the regime")

ids=[p["id"] for p in posts];assert len(set(ids))==len(ids)
spec={"brandFrom":"posts.json","sources":"sources","out":"2026-12-screens","posts":posts}
json.dump(spec,open(sys.argv[1],"w"),indent=1,ensure_ascii=False)
print(len(posts))
