# Builds posts-dec26.json (StrategyDynamics Dec 2026 set) from Sean's screenshots in sources/dec26/.
#   python3 visuals/strategydynamics/build_dec26.py visuals/strategydynamics/posts-dec26.json
#   python3 visuals/tools/make_posts.py visuals/strategydynamics/posts-dec26.json
import json,sys
S=lambda n:n if isinstance(n,str) else f"dec26/IMG_{n}.PNG"
OWN="From the founder's own account in the app (his own systems), not a customer and not a live account"
FINE="Real runs from the founder's own account, with spread and commission. Backtests and forward tests do not promise future results. Trading can lose money."
RED,GRN,BLU,AMB,VIO="#FF8A8A","#4EF0A0","#8EC2FF","#FDB37A","#C4B5FD"
def part(n,crop,label=None,col=None,h=None):
    d={"src":S(n),"crop":crop}
    if label:d["label"]=label
    if col:d["labelColor"]=col
    if h:d["h"]=h
    return d
def pan(parts,y,x=64,w=952,gap=0,dir="col",h=None):
    d={"x":x,"y":y,"w":w,"parts":parts}
    if gap:d["gap"]=gap
    if dir!="col":d["dir"]=dir
    if h:d["h"]=h
    return d
def vis(n,crop,x,y,w,**k):
    d={"src":S(n),"crop":crop,"x":x,"y":y,"w":w};d.update(k);return d

K=2868/1320
BOT=1100
def fitv(n,crop,y,bottom=BOT,maxw=952,**k):
    cw,ch=crop[2]-crop[0],crop[3]-crop[1]
    w=min(maxw,(bottom-y)*cw/(K*ch))
    d={"src":S(n),"crop":crop,"x":round((1080-w)/2),"y":y,"w":round(w)};d.update(k);return d
def fitp(parts,y,bottom=BOT,maxw=952):
    r=sum((p["crop"][3]-p["crop"][1])/(p["crop"][2]-p["crop"][0]) for p in parts)
    w=min(maxw,(bottom-y)/(K*r))
    return {"x":round((1080-w)/2),"y":y,"w":round(w),"parts":parts}
posts=[]
def post(id,slug,feature,pillar,wash,kicker,headline,shows,angle,facts,**k):
    p={"id":id,"slug":slug,"feature":feature,"pillar":pillar,"wash":wash,"kicker":kicker,"headline":headline}
    p.update(k);p.setdefault("bottomScrim",150);p["fine"]=FINE
    p["shows"]=shows;p["angle"]=angle;p["facts"]=[OWN]+facts;posts.append(p)

# ── Lab notebook ──
post("01","lab-minus-83","Lab notebook","Educational Principles","amber","Lab notebook · Nasdaq 100",
 "Not every idea|*makes it.",
 "A backtest card for EMA 9 VWAP cross candle entry on Nasdaq 100, 5 minute bars, shown as a huge red -83.1% over its falling balance curve, graded D.",
 "Honesty about finding winners: most ideas fail, and a backtest is the cheap place to find out.",
 ["EMA 9 VWAP cross candle entry, Nasdaq 100, 5 minute bars, Dec 2025 to Dec 2026","Net -83.1%, 1,431 trades, profit factor 0.72, win rate 30%, max equity drawdown 83.7%","Graded D"],
 numbers=[{"text":"−83.1%","x":52,"y":395,"size":230,"color":RED,"label":"1,431 trades · profit factor 0.72 · grade D"}],
 panels=[pan([part(7895,[.07,.46,.95,.72])],y=730,h=None)],
 cta="Test your idea")
posts[-1]["panels"][0]["parts"][0]["h"]=360
post("02","lab-no-edge","Raw edge","Educational Principles","violet","Lab notebook · DR Gold Asia",
 "+51% on the backtest.|*No edge underneath.",
 "Two crops joined: the home screen's latest backtest card for DR Gold Asia at +51%, above the Raw edge stress test for the same system marked Failed, reading No edge, with its close-after table.",
 "A good-looking backtest can still have no edge in its entries. The Raw edge test takes every exit away to check.",
 ["DR Gold Asia, gold: latest backtest +51%, profit factor 1.48","Raw edge test failed: No edge, middle profit factor 0.58, 1.07 without costs, 358 trades","Raw edge closes every trade after 1, 3, 5, 10 or 20 bars"],
 headSize=76,
 panels=[pan([part(7853,[.045,.585,.955,.685],"The backtest",BLU),part(7899,[.045,.43,.955,.655],"Raw edge",RED)],y=400)],
 cta="Stress yours")
post("03","lab-six-of-14","Stress test","Educational Principles","green","Lab notebook · 14 stress tests",
 "Is it ready?|*Not yet.",
 "A big 6/14 over the stress test header for DR Gold Asia: 6 of 14 held, 4 near, 2 failed, with the row of coloured step dots running Edge, Luck, Holds up, Pays, Ready.",
 "Fourteen stress tests in a row. Passing some is not a green light; the near and failed ones say what to look at.",
 ["DR Gold Asia, gold","Stress test: 6 of 14 held, 4 near, 2 failed, 2 not run","14 tests grouped Edge, Luck, Holds up, Pays, Ready"],
 numbers=[{"text":"6/14","x":52,"y":400,"size":260,"label":"stress tests held · 4 near · 2 failed"}],
 panels=[pan([part(7913,[.03,.15,.97,.31])],y=760)],
 cta="Stress yours")
posts[-1]["panels"][0]["parts"][0]["h"]=330
post("04","lab-lucky-hour","Before money","Educational Principles","amber","Lab notebook · before money",
 "One hour|*carried it.",
 "A close crop of the Before money checklist, 5 of 8 marked Failed, with check 7, Not one lucky hour, failing: 1:00 carries it.",
 "The last checks before real money look for the trap a curve hides, like a profit that all comes from one hour.",
 ["Before money: 8 checks, 5 of 8 passed, marked Failed","Not one lucky hour: 16 of 38 unseen trades entered at 1:00 UTC made $1,680, the other 22 made -$81","Not luck failed: profit factor 0.48 to 2.31"],
 sub="16 of 38 unseen trades opened at 1:00 UTC made $1,680. The other 22 made −$81.",
 panels=[pan([part(7914,[.03,.035,.97,.14],"Before money",AMB),part(7914,[.03,.735,.97,.84],"Check 7",RED)],y=560)],
 cta="Check yours")
post("05","lab-three-died","Breed","Educational Principles","violet","Lab notebook · Breed",
 "3 tested.|*3 died.",
 "A breed of two gold systems running: the family tree with red dead children, a falling red trail on the chart, and the counter reading tested 3, alive 0, died 3.",
 "Breeding two systems does not guarantee a better child. Most die, and the app shows why.",
 ["Breeding Asian Range Breakout with DR Gold Asia, net profit over the last 5 years","Generation 1 of 3: 75 of 122 settings run, tested 3, alive 0, died 3"],
 headSize=100,
 panels=[pan([part(7887,[.0,.09,1,.62],h=430),part(7887,[.02,.72,.98,.96],h=230)],y=470)],
 cta="Breed yours")
post("06","lab-forward-red","Forward test","Educational Principles","amber","Lab notebook · forward test",
 "25 systems on new bars.|*Down so far.",
 "The Forward screen: 25 systems on new bars, together at -$2,138 (closed -$2,263, open +$125), with the orange combined line and the day-by-day calendar of green and red days.",
 "Forward testing is where backtests meet bars they have never seen. Some weeks it is red, and that is the point of running it before money.",
 ["25 systems forward testing on new bars, as one account","-$2,138 together: closed -$2,263 across 160 trades, open +$125 on 3 positions","Day by day from 16 Nov: 9 up, 8 down"],
 headSize=72,
 panels=[pan([part(7917,[.03,.06,.97,.55],h=520),part(7917,[.03,.56,.97,.74],"Day by day",AMB,h=210)],y=410)],
 cta="Seat yours forward")

# ── Build your own bot ──
post("07","build-not-for-sale","Build your own bot","Product Showcase","green","Asked a lot",
 "Is the bot|for sale?|*No. You build yours.",
 "A statement card with no screenshot: the question 'Is the bot for sale?' answered 'No. You build yours.' over a huge faint question mark.",
 "StrategyDynamics is not a bot shop. It is where you build, test and export your own automated systems.",
 ["StrategyDynamics sells no bot: you build your own systems","Describe an idea, decode a screenshot or code, or hunt with Edge Finder; then backtest, stress, forward test and export"],
 headSize=104,textY=300,
 sub="Describe your idea, test it hard, export it to your platform. The system is yours.",
 ghost=[{"text":"?","x":600,"y":380,"size":900}],bottomScrim=0,cta="Build yours")
post("08","build-export-targets","Export","Product Showcase","amber","Your system, your platform",
 "We don't sell a bot.|*You export your own.",
 "The Deploy sheet for a system called Breakout retest held level, listing its exports: cTrader cBot, MetaTrader 5, MetaTrader 4, TradingView Pine Script alerts, Python, and an agent package.",
 "Every system you build exports as code for the platform you trade on, checked against the engine before you get it.",
 ["Exports: cTrader cBot (C#), MetaTrader 5 (MQL5), MetaTrader 4 (MQL4), TradingView (Pine Script v6 alerts), Python, Agent package","Each export is checked on a worker against the engine before you see it","Code export is on Institutional"],
 headSize=76,
 visuals=[vis(7916,[.03,.165,.97,.76],64,430,952,h=690)],
 cta="Export yours")
post("09","build-describe-it","Build","Product Showcase","blue","Build",
 "Describe it.|*It becomes a system.",
 "Two crops joined: the Build card where you type your idea in plain words with a Build me this button, and the Decode card that turns a chart screenshot, PDF, code, video transcript or link into a system.",
 "Building your own automated system starts with words, a screenshot or code you already have.",
 ["Build: explain the idea in plain words, then Build me this","Decode: a chart screenshot, a PDF, Pine, MQL or Python code, a video transcript or a link to a post"],
 panels=[pan([part(7858,[.03,.315,.97,.545],"Your idea",BLU),part(7861,[.03,.16,.97,.3],"Or decode it",VIO)],y=430)],
 cta="Build yours")

# ── Stress tests ──
post("10","stress-walk-forward","Walk-forward","Product Showcase","green","Stress test 6 of 14",
 "Cut the history up.|*Does each part pay?",
 "A close crop of the Walk-forward test, held: 5 of 6 periods made money on their own, six window bars over the balance line, one red.",
 "Walk-forward splits the history into windows so one great year cannot hide five bad ones.",
 ["Walk-forward on DR Gold Asia: held, 5 of 6 periods made money on their own","Periods: +6%, -2%, +12%, +10%, +7%, +10%"],
 headSize=76,
 visuals=[vis(7905,[.04,.215,.96,.6],64,420,952,h=720)],cta="Stress yours")
post("11","stress-terrain","Stability terrain","Product Showcase","green","Stress test 7 of 14",
 "One lucky peak|*or solid ground?",
 "The Stability terrain: a 3D surface of profit factor as two settings move, green where neighbours agree and red where money was lost, marked near.",
 "Move each setting a notch. If the neighbours agree it is robust; if only one spot works it is a lucky peak.",
 ["Stability terrain on DR Gold Asia: near","Robust: target 5, body ATR 0.4, profit factor 1.50, neighbours 1.48","16 engine runs on the same bars"],
 visuals=[vis(7906,[.03,.45,.97,.94],64,420,952,h=700)],cta="Stress yours")
post("12","stress-hours","Hours and weekdays","Educational Principles","amber","Stress test 9 of 14",
 "57% of the profit|*came from one hour.",
 "A close crop of the Hours and weekdays heatmap, marked near: 57% of the profit came from its best hour, 00:00, with a grid of green and red hour by weekday boxes.",
 "Is the profit spread over the hours it trades, or carried by one? A weak hour is a question to test, not a cut to make.",
 ["Hours and weekdays on DR Gold Asia: near","57% of the profit came from its best hour, 00:00 UTC","Best hour +24%, weakest day Tuesday -1%, 7 hours traded"],
 headSize=78,
 visuals=[vis(7908,[.04,.355,.96,.78],64,420,952,h=700)],cta="Stress yours")
post("13","stress-monte-carlo","Monte Carlo","Product Showcase","blue","Stress test 3 of 14",
 "Same trades.|*400 different orders.",
 "Full bleed Monte Carlo fan: 400 shuffled futures of the same trades, the luckiest in green, the typical in blue and the unluckiest in red, marked failed.",
 "Shuffle the same trades 400 times to see how bad the run could have been with worse luck.",
 ["Monte Carlo, 400 futures, on DR Gold Asia: failed","Worst 5% +10%, typical +30%, best 5% +50%","7% of futures touch a 10% drawdown"],
 headSize=88,textY=150,
 visuals=[vis(7902,[.05,.20,.95,.84],0,0,1080,h=1350,r=0,flat=True,opacity=.92)],topScrim=460,bottomScrim=330,cta="Stress yours")
post("14","stress-without-best","Without the best trades","Educational Principles","green","Stress test 4 of 14",
 "Take out the|*10 best trades.",
 "A big +28% beside the Without the best trades test, held: the result with the top 1, 3, 5 and 10 winners removed, still in profit.",
 "If a system only works because of a few huge winners, it is fragile. This test removes them.",
 ["Without the best trades on DR Gold Asia: held","All trades +51%; without the top 10 still +28%, profit factor 1.27"],
 numbers=[{"text":"+28%","x":52,"y":390,"size":240,"label":"still in profit without them"}],
 panels=[pan([part(7903,[.04,.225,.96,.47])],y=740)],cta="Stress yours")
posts[-1]["panels"][0]["parts"][0]["h"]=360
post("15","stress-verify","Verify","Product Showcase","blue","Stress test 10 of 14",
 "Before your test.|*With real rollover costs.",
 "The Verify test: your test held at +50.7%, the earlier years too thin to judge, and rollover costs held at +50.4%.",
 "Run the years before your test, and your test again with wide rollover spreads, before believing it.",
 ["Verify on DR Gold Asia: near","Your test Jun 2023 to Dec 2026 held, +50.7%, profit factor 1.48","Earlier years too thin; with rollover costs held, +50.4%"],
 headSize=76,
 visuals=[vis(7909,[.04,.44,.96,.895],64,430,952,h=690)],cta="Stress yours")
post("16","stress-challenge-race","Challenge race","Product Showcase","amber","Stress test 11 of 14",
 "Start it on any day.|*How often does it pass?",
 "The Challenge race for an FTMO style challenge: 47% passed, a fan of green paths racing to the +10% target and the -10% max loss.",
 "Started on any day, how often does the system pass a prop challenge before it fails?",
 ["Challenge race, FTMO rules on DR Gold Asia: near","47% passed, 2 failed, 157 still racing","Target 10%, max loss 10%, daily 5%, 60 days; typically 40 days to pass"],
 headSize=76,
 visuals=[vis(7910,[.04,.44,.96,.94],64,430,952,h=700)],cta="Race yours")

# ── Prop passes / portfolio ──
post("17","prop-tuned-vs-original","Prop passes","Educational Principles","green","Prop passes · simulated",
 "More payouts.|*More accounts lost.",
 "Side by side numbers for a portfolio tuned for prop passes against the original: payouts 11 to 12, but accounts lost 2 to 11 and max drawdown 18.4% to 44.0%.",
 "Tuning for payouts has a price. The app shows the original beside the tuned line so you can see what it cost.",
 ["Three-system gold portfolio, prop passes test, Dec 2024 to Nov 2026, two stage $100,000, $488 a challenge","Original vs tuned: challenges bought 3 vs 12, payouts 11 vs 12, accounts lost 2 vs 11","Max drawdown 18.4% vs 44.0%, back per $1 of fees 81.13x vs 25.36x"],
 headSize=80,
 visuals=[vis(7882,[.04,.11,.96,.385],64,440,952)],cta="Test your portfolio")
post("18","portfolio-who-carried","Portfolio","Product Showcase","amber","Portfolio",
 "2 of 3 systems|*made 86% of the gains.",
 "Two crops joined: Who carried it, the bar splitting gains between three systems, and Portfolio by family with trend and breakout holding 67% of the book.",
 "A portfolio test shows who carries the book, and whether the systems all lean the same way.",
 ["Three-system portfolio: 2 of 3 systems made 86% of the gains","Breakout retest held level 48% of gains, the next 39%, the third 14%","Trend and breakout hold 67% of the book, counter-trend 33%"],
 headSize=78,
 panels=[pan([part(7878,[.03,.155,.97,.385]),part(7878,[.03,.42,.97,.56])],y=440)],cta="Test your portfolio")
post("19","portfolio-one-account","Portfolio","Product Showcase","green","Systems as one account",
 "+152%",
 "A big +152% over the portfolio's combined curve, with red bands where two or more systems lost at once.",
 "Run your systems together as one account to see the combined curve and when they lose at the same time.",
 ["Systems as one account: +152%, max drawdown 13.1%, Sharpe 2.07, 108 days losing together","Red bands: two or more systems losing at once"],
 headSize=200,textY=130,
 visuals=[vis(7877,[.03,.255,.97,.6],64,470,952,h=640)],cta="Test your portfolio")

# ── Edge Finder / breed / optimise ──
post("20","hunt-curves","Edge Finder","Product Showcase","violet","Edge Finder · gold · 30m",
 "286 settings.|*Racing at once.",
 "Full bleed Edge Finder hunt on gold, 30 minute bars: hundreds of faint trails with the best in bright green at +50% and dying ideas in red.",
 "Edge Finder writes ideas from your picks and races their settings on your market, showing which survive.",
 ["Edge Finder hunting gold, 30 minute bars, trend and breakout, last 2 years","Generation 1 of 3: 250 of 286 settings run, tested 3, alive 1, died 2","Best: Slope pullback trend, +50%, 150 trades"],
 headSize=88,
 visuals=[vis(7919,[0,.07,1,.66],0,0,1080,h=1350,r=0,flat=True)],topScrim=440,bottomScrim=420,cta="Start a hunt")
post("21","hunt-brief","Edge Finder","Product Showcase","violet","Edge Finder",
 "Pick the pieces.|*It writes the ideas.",
 "Two crops joined: the Edge Finder planets of mood, concept, indicators, filters, time, entry and exits, and the brief it writes from your picks in coloured words.",
 "You choose the kind of market and the building blocks; Edge Finder turns them into ideas and tests them.",
 ["Edge Finder: pick mood, concept, indicators, filters, time, entry and exits","32 recipes from the picks; 18 ideas tested, drawn across them","Hunts are on Pro"],
 panels=[pan([part(7884,[.03,.115,.97,.42],h=380),part(7885,[.0,.515,1,.72],"The brief",VIO,h=330)],y=420)],cta="Start a hunt")
post("22","breed-survivors","Breed","Product Showcase","violet","Breed",
 "Two parents.|*3 survived.",
 "A breed checkpoint: the family tree across two generations, green survivors and red dead, the green curves, and 3 survived generation 2 with the best at +59%.",
 "Breed two of your systems and let the children compete; the app keeps the ones that survive the unseen data.",
 ["Breeding Convexity TraderS with a gold system, last 2 years","Generation 2 checkpoint: 6 tested, 3 survived, 1 traded too little, 1 over the drawdown limit","Best: H1 stack breakout, NY hours, +59%, 157 trades"],
 headSize=92,
 panels=[pan([part(7894,[.0,.1,1,.62],h=470),part(7894,[.03,.63,.97,.84],h=250)],y=420)],cta="Breed yours")
post("23","optimise-robust","Optimise","Educational Principles","blue","Optimise",
 "Not the best pass.|*The robust one.",
 "The optimiser's map of 90 passes with a ringed robust pick, locked, over the variant equity curves.",
 "The top pass is often a lucky spot. The robust pick sits where its neighbours agree.",
 ["Optimise on a Nasdaq 100 daily system: 90 of 90 passes","Robust pick: in-sample +83.7%, whole window +109.7%, max drawdown -9.0%"],
 headSize=80,
 visuals=[vis(7923,[.03,.035,.97,.58],64,420,952,h=700)],cta="Optimise yours")
post("24","optimise-lightning","Optimise","Product Showcase","blue","Optimise · 300 passes",
 "Watch it|*converge.",
 "Full bleed optimiser mid run: a dark map of passes with lightning striking towards the robust pick, status converging.",
 "The optimiser searches the settings and shows where the robust pick settles as it goes.",
 ["Optimise: 300 passes, status converging","Best in-sample so far +125.4%, with the robust pick ringed on the map of trailing stop against swing size"],
 headSize=96,
 visuals=[vis(7937,[0,.09,1,.66],0,0,1080,h=1350,r=0,flat=True)],topScrim=430,bottomScrim=360,cta="Optimise yours")

# ── Backtest / forward / replay / report ──
post("25","backtest-under-curve","Backtest","Product Showcase","blue","Backtest · Nikkei 225",
 "+52.2%.|*Here's what's under it.",
 "Two crops joined: the backtest curve for Breakout retest held level, blue in-sample then green unseen, above its numbers table split whole, in-sample and unseen.",
 "Every backtest splits into the part it was built on and the unseen part, with the numbers for each.",
 ["Breakout retest held level, Nikkei 225, 30 minute bars, Dec 2024 to Dec 2026","Net +52.2%: in-sample +32.5%, unseen +15.3%","Profit factor 1.40, 248 trades, win rate 17%, max equity drawdown 11.6%"],
 headSize=78,
 panels=[pan([part(7863,[.03,.43,.97,.69],"The curve",BLU,h=330),part(7864,[.03,.5,.97,.82],"The numbers",GRN,h=420)],y=410)],cta="Test your idea")
post("26","forward-three-lines","Forward test","Product Showcase","amber","Forward test",
 "Built. Unseen.|*Then new bars.",
 "A forward test card for Asia range break retest: the line runs blue in-sample, green unseen, then orange on new bars since it was seated, +3.2%.",
 "Seat a system forward and watch it run on bars it has never seen, next to its backtest.",
 ["Asia range break retest, gold, 15 minute bars","Forward test +3.2%: 6 trades closed, +$1,597","Whole record 77 trades, profit factor 1.60, max drawdown 9.2%; graded C"],
 headSize=80,
 visuals=[vis(7873,[.03,.185,.97,.66],64,420,952,h=700)],cta="Seat yours forward")
post("27","replay-bar-by-bar","Replay","Product Showcase","blue","Replay",
 "Every trade.|*Bar by bar.",
 "The Replay screen on a Nasdaq 100 daily system: candles with a long entry, target and stop, the play controls, and the running total +0.91R.",
 "Replay any backtest trade by trade on the real candles, with the fills and exits from the engine.",
 ["Replay, Nasdaq 100 daily: 12 of 158 trades, total +0.91R so far","Trade: long 13 May 19, +2.17%, +0.72R, closed by its exit rule"],
 headSize=92,
 visuals=[vis(7927,[.03,.06,.97,.82],64,400,952,h=720)],cta="Replay yours")
post("28","report-one-page","Report","Product Showcase","green","System report",
 "One page.|*The whole record.",
 "The one-page system report for DR Gold New York: curve, numbers, scorecard, stress sums and a month by month grid, with Share the PDF.",
 "Every system has a one-page report you can share as a PDF or image.",
 ["System report for DR Gold New York, gold, 5 minute bars","+15.3%, profit factor 1.67, max drawdown 2.0%, win rate 54%, 166 trades"],
 headSize=92,
 visuals=[vis(7915,[.03,.06,.97,.67],64,400,952,h=720)],cta="Test your idea")

# ── layout overrides (auto-fit, close crops) ──
P={p["id"]:p for p in posts}
def setv(i,v=None,pn=None,**k):
    p=P[i];p.pop("visuals",None);p.pop("panels",None)
    if v:p["visuals"]=v if isinstance(v,list) else [v]
    if pn:p["panels"]=pn if isinstance(pn,list) else [pn]
    p.update(k)
setv("01",pn=fitp([part(7895,[.05,.47,.95,.72])],640),numbers=[{"text":"−83.1%","x":52,"y":360,"size":200,"color":RED,"label":"1,431 trades · profit factor 0.72 · grade D"}])
setv("02",pn=fitp([part(7853,[.045,.595,.955,.695]),part(7899,[.045,.435,.955,.715])],390))
setv("03",pn=fitp([part(7913,[.02,.145,.98,.272])],720))
setv("04",pn=fitp([part(7914,[.03,.095,.97,.235]),part(7914,[.03,.8,.97,.875])],490))
setv("05",pn=fitp([part(7887,[0,.165,1,.285]),part(7887,[0,.40,1,.58]),part(7887,[.03,.84,.97,.95])],420),headSize=90)
setv("06",pn=fitp([part(7917,[.03,.145,.97,.545])],400))
setv("08",v=fitv(7916,[.03,.15,.97,.68],400))
setv("09",pn=fitp([part(7858,[.02,.315,.98,.53]),part(7861,[.02,.312,.98,.52])],420))
setv("10",pn=fitp([part(7905,[.03,.43,.97,.562]),part(7905,[.03,.575,.97,.83])],420))
setv("11",pn=fitp([part(7906,[.03,.54,.97,.84],"Near",AMB)],420))
setv("12",pn=fitp([part(7908,[.03,.425,.97,.765])],420))
setv("13",pn=fitp([part(7902,[.04,.56,.96,.83],"Failed",RED)],430),topScrim=0,bottomScrim=150,headSize=84)
setv("14",pn=fitp([part(7903,[.03,.558,.97,.714])],700))
setv("15",pn=fitp([part(7909,[.03,.535,.97,.83])],420))
setv("16",pn=fitp([part(7910,[.03,.43,.97,.6]),part(7910,[.03,.7,.97,.9])],420))
setv("17",pn=fitp([part(7882,[.03,.17,.97,.495])],420))
setv("18",pn=fitp([part(7878,[.03,.165,.97,.395]),part(7878,[.03,.43,.97,.56])],420))
setv("19",pn=fitp([part(7877,[.03,.24,.97,.565])],450))
setv("20",v=[vis(7919,[0,.13,1,.70],0,0,1080,h=1350,r=0,flat=True)],topScrim=520)
setv("21",pn=fitp([part(7884,[.03,.24,.97,.5]),part(7885,[.02,.545,.98,.715])],420))
setv("22",pn=fitp([part(7894,[0,.165,1,.3]),part(7894,[.02,.66,.98,.835])],420))
setv("23",pn=fitp([part(7923,[.03,.27,.97,.65])],420))
setv("24",pn=fitp([part(7937,[.03,.265,.97,.625])],420),topScrim=0,bottomScrim=150)
setv("25",pn=fitp([part(7863,[.03,.46,.97,.70]),part(7864,[.03,.495,.97,.69])],370),headSize=72)
setv("26",pn=fitp([part(7873,[.03,.165,.97,.275]),part(7873,[.03,.35,.97,.6])],420))
setv("27",pn=fitp([part(7927,[.03,.25,.97,.58]),part(7927,[.03,.715,.97,.79])],420))
setv("28",pn=fitp([part(7915,[.03,.16,.97,.39])],420))

# ── forward test, replacing the old post 06 (Sean 12 Dec: "couple more forward ones instead") ──
P.pop("06");posts[:]=[p for p in posts if p["id"]!="06"]
post("06","forward-nine-systems","Forward test","Product Showcase","amber","Forward test · 9 systems",
 "9 systems.|*Bars they've never seen.",
 "The Forward screen for 9 systems on new bars, together: +$18,557 closed over 37 trades with nothing open, and the orange combined line.",
 "A backtest is a claim. Forward testing runs the systems on new bars, every day, and shows the book as one account.",
 ["9 systems forward testing on new bars, shown together as one account","+$18,557 closed over 37 trades, nothing open","The combined closed line, and the line with open positions, from 17 Nov"],
 headSize=80)
post("29","lab-book-up-system-down","Forward test","Educational Principles","amber","Lab notebook · forward test",
 "The book is up.|*Not every system is.",
 "Two crops joined: the Forward screen for 9 systems together at +$13,552 (closed +$11,402 over 20 trades, open +$2,150 on 4 positions), above one of them, N-bar break pyramid 1R, at -$4,192 closed.",
 "Forward testing shows each system on its own as well as the book, so a losing system is seen early, not hidden in the total.",
 ["9 systems on new bars together: +$13,552, closed +$11,402 over 20 trades, open +$2,150 on 4 positions","N-bar break pyramid 1R: closed -$4,192 (-4.2%), open +$1,852, 5 of 40 trades, 58 of 60 days left"],
 headSize=80)

# ── batch 2 (12 Dec): more text only, full bleed and side by side ──
def fb(n,crop):  # full bleed: crop must be ~0.575 of the source tall for 1080x1350
    return [vis(n,crop,0,0,1080,h=1350,r=0,flat=True)]
def row(parts,y,h,gap=24):
    return {"x":64,"y":y,"w":952,"h":h,"dir":"row","gap":gap,"parts":parts}
post("30","text-win-rate","Win rate","Educational Principles","green","Lab notebook",
 "17% win rate.|*Still +52.2%.",
 "A statement card with no screenshot: 17% win rate, still +52.2%, over a huge faint 17%.",
 "Win rate on its own says little. A system can lose most trades and still finish well up if the winners are big enough.",
 ["Breakout retest held level, Nikkei 225, 30 minute bars, Dec 2024 to Dec 2026","Win rate 17%, net +52.2%, profit factor 1.40, 248 trades"],
 headSize=104,textY=300,sub="Breakout retest held level lost most of its 248 trades and still finished up. Win rate alone tells you very little.",
 ghost=[{"text":"17%","x":330,"y":560,"size":560}],bottomScrim=0,cta="Test your idea")
post("31","text-ideas-die","Edge Finder","Educational Principles","violet","Lab notebook",
 "Most ideas should die.|*Better on a backtest|*than in your account.",
 "A statement card with no screenshot: most ideas should die, better on a backtest than in your account, over a huge faint 2/3.",
 "Killing ideas early is the job. Edge Finder tests ideas against your market and shows which die and why.",
 ["Edge Finder hunt on gold, 30 minute bars: of the first 3 ideas tested, 2 died and 1 survived","Every idea that dies comes with the reason it died"],
 headSize=92,textY=300,sub="On one gold hunt, 2 of the first 3 ideas died. That is the process working.",
 ghost=[{"text":"2/3","x":300,"y":620,"size":520}],bottomScrim=0,cta="Start a hunt")
post("32","text-your-bot","Build your own bot","Product Showcase","amber","Build your own bot",
 "Your bot.|*Your rules.|*Your broker.",
 "A statement card with no screenshot: your bot, your rules, your broker, over huge faint curly brackets.",
 "StrategyDynamics does not sell bots. You build the system, test it, and export it to run on your own broker account.",
 ["Exports: cTrader, MetaTrader 5, MetaTrader 4, TradingView alerts, Python and an agent package","Code export is on Institutional"],
 headSize=118,textY=300,sub="Build it, test it hard, export it to the platform you already use.",
 ghost=[{"text":"{ }","x":380,"y":600,"size":520}],bottomScrim=0,cta="Build yours")
post("33","text-stress-it","Stress test","Educational Principles","blue","14 stress tests",
 "Don't trust a curve.|*Stress it.",
 "A statement card with no screenshot: don't trust a curve, stress it, over a huge faint 14.",
 "A good equity curve is where testing starts. Fourteen stress tests check the edge, the luck, whether it holds up and whether it pays.",
 ["14 stress tests grouped Edge, Luck, Holds up, Pays, Ready","Starter opens 3, Pro 10, Institutional all 14"],
 headSize=110,textY=300,sub="Edge, luck, holds up, pays, ready. Fourteen tests before a single real trade.",
 ghost=[{"text":"14","x":420,"y":560,"size":640}],bottomScrim=0,cta="Stress yours")
post("34","fullbleed-home","Home","Product Showcase","green","Home",
 "Every system you build|*lives here.",
 "Full bleed home screen: a glowing galaxy with orange light trails running to markets like Nasdaq 100 and S&P 500, above the latest backtest card, +51% for DR Gold Asia.",
 "Your systems sit together on one home screen, with the latest backtest a tap away.",
 ["Home screen galaxy with market labels such as Nasdaq 100 and S&P 500","Latest backtest: DR Gold Asia +51%, profit factor 1.48"],
 headSize=84,visuals=fb(7857,[0,.14,1,.715]),topScrim=520,bottomScrim=380,cta="See yours")
post("35","fullbleed-replay-loss","Replay","Educational Principles","blue","Lab notebook · replay",
 "Replay the|*losing ones too.",
 "Full bleed Replay of a gold system on 30 minute bars, total -3.00R so far: a basket of short entries on the chart with its average, moving averages and trail.",
 "Replay shows every trade on the real candles, including the ones that went wrong. Watching the losers teaches more than the total.",
 ["Replay, gold, 30 minute bars: 2 of 189 baskets and trades, total -3.00R so far","Lines shown: EMA 240, 480, 960 and 9600, highest highs"],
 headSize=92,visuals=fb(7928,[0,.12,1,.695]),topScrim=470,bottomScrim=380,cta="Replay yours")
post("36","fullbleed-idea-falls","Edge Finder","Educational Principles","violet","Lab notebook · Edge Finder",
 "Watch an idea|*fall apart.",
 "Full bleed Edge Finder hunt on gold, 30 minute bars: faint trails of settings, one bright blue trail that climbs then falls away, ending low.",
 "Edge Finder shows ideas failing in front of you rather than hiding them. A trail that falls is an idea you did not have to trade.",
 ["Edge Finder hunt on gold, 30 minute bars, trend and breakout, net profit over the last 2 years","One idea's trail climbs, then falls away into the loss"],
 headSize=92,visuals=fb(7918,[0,.08,1,.655]),topScrim=430,bottomScrim=380,cta="Start a hunt")
post("37","fullbleed-optimiser-search","Optimise","Product Showcase","blue","Optimise",
 "Searching.|*Not guessing.",
 "Full bleed optimiser mid run: a dark map of tested settings with a glowing ring around the robust pick so far and lightning towards it, above the variant equity curves.",
 "The optimiser searches the settings and keeps showing where the robust pick sits as it learns.",
 ["Optimise on a Nasdaq 100 system, 300 passes, exploring","The robust pick so far ringed on the map of settings"],
 headSize=100,visuals=fb(7932,[0,.2,1,.775]),topScrim=470,bottomScrim=380,cta="Optimise yours")
post("38","versus-same-system","Stress test","Educational Principles","green","DR Gold Asia · 2 stress tests",
 "Same system.|*Two verdicts.",
 "Side by side stress tests on one gold system: Raw edge marked failed with No edge, and Walk-forward marked held with 5 of 6 periods in profit.",
 "Different stress tests ask different questions, so one system can pass one and fail another. That is why there are fourteen.",
 ["DR Gold Asia, gold","Raw edge: failed, No edge, middle profit factor 0.58","Walk-forward: held, 5 of 6 periods made money on their own"],
 sub="It made money in 5 of 6 windows. Its entries alone showed no edge. Both are true.",
 panels=[row([part(7899,[.045,.43,.955,.86]),part(7905,[.03,.43,.97,.876])],520,h=480)],cta="Stress yours")
post("39","versus-two-ideas","Backtest","Educational Principles","amber","Lab notebook · two backtests",
 "Two ideas.|*Two endings.",
 "Side by side backtest cards: EMA 9 VWAP cross candle entry on Nasdaq 100 at -83.1%, graded D, and Breakout retest held level on Nikkei 225 at +52.2%, graded C.",
 "Most ideas end on the left. Testing is how you find the few that end on the right before risking anything.",
 ["EMA 9 VWAP cross candle entry, Nasdaq 100, 5 minute bars: -83.1%, profit factor 0.72, 1,431 trades, grade D","Breakout retest held level, Nikkei 225, 30 minute bars: +52.2%, profit factor 1.40, 248 trades, grade C"],
 sub="One lost 83.1%. One made 52.2%. Same app, same costs, same tests.",
 panels=[row([part(7895,[.03,.15,.97,.73]),part(7863,[.03,.15,.97,.70])],490,h=610)],cta="Test your idea")
post("40","bignum-regime","Regime","Product Showcase","green","Stress test 8 of 14",
 "Quiet and busy.|*Up and down.",
 "A big 12/15 over the Regime test's profit by quarter bars: 12 of 15 quarters made money, held.",
 "Does a system only work in one kind of market? Regime splits the record by quarter, volatility and trend.",
 ["Regime on DR Gold Asia: held, 12 of 15 quarters made money","Made the most in up trend, +27.9% over 233 trades"],
 numbers=[{"text":"12/15","x":52,"y":400,"size":240,"label":"quarters made money"}],
 panels=[fitp([part(7907,[.03,.585,.97,.755])],720)],cta="Stress yours")
post("41","bignum-missed-trades","Missed trades","Product Showcase","green","Stress test 5 of 14",
 "Miss 1 trade in 10.|*Still in profit?",
 "A big 100% over the Missed trades histogram: skipping one trade in ten at random, 300 of 300 runs still ended in profit.",
 "Real life misses trades. This test skips one in ten at random, hundreds of times, to see if the system still makes money.",
 ["Missed trades, skip 1 in 10, on DR Gold Asia: held","100% still in profit, 300 of 300 runs","Worst 5% +38%, typical +46%, best 5% +53%"],
 numbers=[{"text":"100%","x":52,"y":400,"size":240,"label":"of 300 runs still in profit"}],
 panels=[fitp([part(7904,[.04,.565,.96,.742])],720)],cta="Stress yours")
post("42","bignum-average-trade","Average trade and costs","Educational Principles","blue","Stress test 2 of 14",
 "Big enough|*to pay the spread?",
 "A big +0.23R over the Average trade and costs bars by year: the average trade after spread and slippage, held.",
 "If the average trade is too small, spread and slippage eat it. This test checks there is room to spare.",
 ["Average trade and costs on DR Gold Asia: held","Average trade +0.23R over 358 trades, aiming for 0.10R or more","By year: 2023 +0.22R, 2024 +0.08R, 2025 +0.28R, 2026 +0.34R"],
 numbers=[{"text":"+0.23R","x":52,"y":400,"size":220,"label":"average trade after costs"}],
 panels=[fitp([part(7900,[.03,.545,.97,.688])],720)],cta="Stress yours")
post("43","trades-how-closed","Trade list","Product Showcase","blue","Every trade",
 "How did|*each trade end?",
 "Two crops joined: How trades closed, split by exit rule, stop, gapped stop and target with the average result of each, above the first trades in the list.",
 "Behind every backtest total is a list of trades you can open, with how each one ended.",
 ["Nasdaq 100 daily system: 158 trades, 117 in-sample, 41 unseen","How trades closed: by the exit rule 120 at +1.52% average, stop 35 at -3.00%, gapped stop 2 at -4.16%, target 1 at +10.16%"],
 panels=[fitp([part(7926,[.03,.135,.97,.27]),part(7926,[.03,.275,.97,.455])],420)],cta="Test your idea")
post("44","hunt-every-death","Edge Finder","Product Showcase","violet","Breed",
 "Every child tested.|*Every death explained.",
 "The Tested list from a breed: five children alive with their profit, profit factor and trades, and one marked died with the reason.",
 "When an idea dies the app says why, so you learn what your market punishes.",
 ["Breed tested list: 5 alive, 1 died","Best H1 stack breakout, NY hours, +59%, profit factor 2.96, 157 trades","Stack-gated level cross died: drawdown above the 12% limit"],
 headSize=78,
 panels=[fitp([part(7893,[.03,.5,.97,.985])],420)],cta="Breed yours")
post("45","portfolio-tuned-less","Portfolio","Educational Principles","green","Portfolio test",
 "Tuned for less drawdown.|*Less return too.",
 "The portfolio test's Tuned against the original chart: the tuned line at +347.7% against the original at +408.8%, with red bands where two systems were down together.",
 "Tuning trades one thing for another. The app keeps the original beside the tuned version so you see the cost.",
 ["Three-system gold portfolio, Dec 2024 to Nov 2026","Tuned for less drawdown: +347.7% tuned vs +408.8% original","Max drawdown 17.3% tuned vs 18.4% original"],
 headSize=74,
 panels=[fitp([part(7880,[.03,.335,.97,.705])],420)],cta="Test your portfolio")
P={p["id"]:p for p in posts}
setv("06",pn=fitp([part("dec26/fwd-a.jpg",[.04,.004,.96,.46])],400),cta="Seat yours forward")
P["29"]["cta"]="Seat yours forward"
setv("29",pn=fitp([part("dec26/fwd-b.png",[.04,.128,.96,.542]),part("dec26/fwd-b.png",[.04,.553,.96,.693])],400))

# ── Carousels: the 14 stress tests, three at a time (cover + slides) ──
def tslide(n,name,head,sub,shows,parts,y=450):
    return {"kicker":f"Test {n} of 14 · {name}","headline":head,"sub":sub,"shows":shows,"headSize":72,"panels":[fitp(parts,y)]}
T={
 1:tslide(1,"Raw edge","Take every exit away.|*Do the entries still work?","DR Gold Asia: no edge. Middle profit factor 0.58 with costs.","The Raw edge test on DR Gold Asia, failed: No edge, with its close-after table.",[part(7899,[.045,.435,.955,.715])]),
 2:tslide(2,"Average trade","Big enough|*to pay the spread?","Held: +0.23R a trade over 358 trades.","Average trade and costs on DR Gold Asia, held: +0.23R a trade, by year.",[part(7900,[.03,.545,.97,.688])]),
 3:tslide(3,"Monte Carlo","Same trades.|*400 different orders.","Failed: 7% of the reshuffled runs touch a 10% drawdown.","The Monte Carlo fan for DR Gold Asia, failed.",[part(7902,[.04,.56,.96,.83])]),
 4:tslide(4,"Without the best","Take out the|*10 best trades.","Held: still +28%, down from +51%.","Without the best trades on DR Gold Asia, held: +28% without the top 10.",[part(7903,[.03,.558,.97,.714])]),
 5:tslide(5,"Missed trades","Miss 1 trade in 10.|*Still in profit?","Held: 300 of 300 runs still made money.","Missed trades on DR Gold Asia, held: 100% of 300 runs in profit.",[part(7904,[.04,.565,.96,.742])]),
 6:tslide(6,"Walk-forward","Cut the history up.|*Does each part pay?","Held: 5 of 6 periods made money on their own.","Walk-forward on DR Gold Asia, held: six period bars, five green.",[part(7905,[.03,.43,.97,.562]),part(7905,[.03,.575,.97,.83])]),
 7:tslide(7,"Stability terrain","One lucky peak|*or solid ground?","Near: profit factor 1.50, its neighbours 1.48.","The Stability terrain for DR Gold Asia, near.",[part(7906,[.03,.54,.97,.84])]),
 8:tslide(8,"Regime","Quiet and busy.|*Up and down.","Held: 12 of 15 quarters made money.","Regime on DR Gold Asia, held: profit by quarter.",[part(7907,[.03,.585,.97,.755])]),
 9:tslide(9,"Hours and weekdays","Spread out,|*or one lucky hour?","Near: 57% of the profit came from one hour.","Hours and weekdays on DR Gold Asia, near: profit by hour and weekday.",[part(7908,[.03,.425,.97,.765])]),
 10:tslide(10,"Verify","Before your test.|*With real rollover costs.","Near: with rollover costs, still +50.4%.","Verify on DR Gold Asia, near: the years before the test and the rollover cost run.",[part(7909,[.03,.535,.97,.83])]),
 11:tslide(11,"Challenge race","Start it on any day.|*How often does it pass?","Near: 47% passed under FTMO rules.","The Challenge race on DR Gold Asia, near: 47% passed.",[part(7910,[.03,.43,.97,.6]),part(7910,[.03,.7,.97,.9])]),
 12:tslide(12,"Prop passes","Run it as prop accounts.|*What's left after fees?","Held: 2 accounts passed, 0 lost, +$19,832 after fees.","Prop passes in Stress on DR Gold Asia, held: 2 accounts passed, 3 bought, 0 lost, +$19,832 after fees.",[part(7912,[.03,.425,.97,.73])]),
 13:tslide(13,"Code parity","Does the code trade|*exactly like the test?","Every export is checked against the engine before you get it.","The Deploy list of export targets, with the note that each export is checked on a worker with its parity against the engine.",[part(7916,[.03,.15,.97,.49])]),
 14:tslide(14,"Before money","8 checks|*before real money.","Failed: 5 of 8. One hour carried the unseen profit.","Before money, 8 checks on a gold system: 5 of 8, failed, with the checks listed.",[part(7914,[.03,.095,.97,.35])]),
}
TF={1:"Raw edge: failed, No edge, middle profit factor 0.58 with costs, 358 trades",2:"Average trade and costs: held, +0.23R a trade over 358 trades",3:"Monte Carlo, 400 reshuffles: failed, 7% touch a 10% drawdown",
 4:"Without the best trades: held, +51% with all trades, +28% without the top 10",5:"Missed trades, skip 1 in 10: held, 300 of 300 runs in profit",6:"Walk-forward: held, 5 of 6 periods made money",
 7:"Stability terrain: near, profit factor 1.50, neighbours 1.48",8:"Regime: held, 12 of 15 quarters made money",9:"Hours and weekdays: near, 57% of the profit from its best hour",
 10:"Verify: near, with rollover costs still +50.4%",11:"Challenge race, FTMO rules: near, 47% passed",12:"Prop passes: held, 2 accounts passed, 3 bought, 0 lost, +$19,832 after fees, Forex two stage $100,000, $488 a challenge",
 13:"Code parity: every export is checked on a worker against the engine before you see it",14:"Before money: 8 checks, 5 of 8 passed, marked Failed; one hour (1:00 UTC) carried the unseen profit"}
CAR=[("46","carousel-stress-1","Is it an edge,|*or a lucky curve?","Part 1 of 5",[1,2,3],"1–3","violet"),
     ("47","carousel-stress-2","Was it luck?|*Three ways to check.","Part 2 of 5",[4,5,6],"4–6","green"),
     ("48","carousel-stress-3","Does it hold up|*when things change?","Part 3 of 5",[7,8,9],"7–9","blue"),
     ("49","carousel-stress-4","Would it|*actually pay?","Part 4 of 5",[10,11,12],"10–12","amber"),
     ("50","carousel-stress-5","Ready|*for real money?","Part 5 of 5",[13,14],"13–14","green")]
for cid,slug,head,part_,tests,gh,wash in CAR:
    names=", ".join(T[t]["kicker"].split(" · ")[1] for t in tests)
    slides=[dict(T[t]) for t in tests]; slides[-1]["cta"]="Stress yours"
    post(cid,slug,"Stress test","Educational Principles",wash,f"14 stress tests · {part_}",head,
     f"A carousel cover: {part_} of the 14 stress tests, tests {gh.replace('–',' to ')}: {names}. Swipe for one test per slide, all on DR Gold Asia, a gold system.",
     f"The 14 stress tests explained a few at a time. {part_}: {names}, each with what it asks and what it found on one real system.",
     ["DR Gold Asia, gold"]+[TF[t] for t in tests]+["Stress runs 14 tests; Starter opens 3, Pro 10, Institutional all 14"],
     sub=f"Tests {gh}: {names}. One real gold system, every result shown.",
     headSize=100,textY=300,bottomScrim=0,counter=f"1/{len(tests)+1}",swipe="Swipe",cta="",
     ghost=[{"text":gh,"x":200 if len(gh)<4 else 90,"y":640,"size":380 if len(gh)<4 else 270}],slides=slides)
posts.sort(key=lambda p:p["id"])
posts_ids=[p["id"] for p in posts]
assert len(set(posts_ids))==len(posts_ids)
spec={"brandFrom":"posts.json","sources":"sources","out":"2026-12-screens","posts":posts}
json.dump(spec,open(sys.argv[1],"w"),indent=1,ensure_ascii=False)
print(len(posts))
