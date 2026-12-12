# Builds posts-dec26.json (Sealed Dec 2026 recut: the launch screens in the new layouts).
#   python3 visuals/sealed/build_dec26.py visuals/sealed/posts-dec26.json
#   python3 visuals/tools/make_posts.py visuals/sealed/posts-dec26.json
import json,os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from build_spec import head_size
S=lambda n:f"app/{n}.png"
K=2622/1206
BOT=1100
LIME,WAX,GOLD,AMB,PACT="#C6F24A","#F26472","#E8C765","#F0A04A","#7FB6E6"
def part(n,crop,**k):
    d={"src":S(n),"crop":crop};d.update(k);return d
def vis(n,crop,x,y,w,**k):
    d={"src":S(n),"crop":crop,"x":x,"y":y,"w":w};d.update(k);return d
def fitp(parts,y,bottom=BOT,maxw=952):
    r=sum((p["crop"][3]-p["crop"][1])/(p["crop"][2]-p["crop"][0]) for p in parts)
    w=min(maxw,(bottom-y)/(K*r))
    return {"x":round((1080-w)/2),"y":y,"w":round(w),"parts":parts}
def fb(n,crop): return [vis(n,crop,0,0,1080,h=1350,r=0,flat=True)]
def row(parts,y,h,gap=24): return {"x":64,"y":y,"w":952,"h":h,"dir":"row","gap":gap,"parts":parts}
posts=[]
def post(slug,feature,pillar,wash,kicker,headline,shows,angle,facts,**k):
    p={"id":f"{len(posts)+1:02d}","slug":slug,"feature":feature,"pillar":pillar,"wash":wash,"kicker":kicker,"headline":headline}
    k.setdefault("headSize",head_size(headline,k.pop("headMax",78)))
    p.update(k);p.setdefault("bottomScrim",150);p.setdefault("callouts",[])
    p["shows"]=shows;p["angle"]=angle;p["facts"]=facts;posts.append(p)
def TXT(**k):
    d=dict(textY=300,bottomScrim=0);d.update(k);return d

# ── Text only ──
post("text-no-retro-edits","Sealed days lock","honest","wax","The rule",
 "No retro-edits.|*Sealed is sealed.",
 "A statement card with no screenshot: no retro-edits, sealed is sealed, over a huge faint S.",
 "Once a night is sealed it locks forever, so the wall is an honest record you cannot tidy up later.",
 ["Sealed days lock forever: no retro-edits","One press a night seals the day"],
 sub="Once the wax sets, the night is final. Your wall stays honest.",
 ghost=[{"text":"S","x":560,"y":420,"size":900}],cta="Earn the close",**TXT(headMax=96))
post("text-eighty-holds","80% holds the day","honest","amber","Kind by design",
 "Short of perfect?|*80% still holds.",
 "A statement card with no screenshot: short of perfect, 80% still holds, over a huge faint 80%.",
 "Sealed is strict about honesty, not about perfection. A day at 80% or more holds the streak.",
 ["80% holds the day and the run","Scheduled rest days seal by design","One missed day a week can be mended"],
 sub="Hold 80% and the day, and the run, still stand. No loser language.",
 ghost=[{"text":"80%","x":250,"y":600,"size":520}],cta="Hold the day",**TXT(headMax=96))
post("text-private","Private by design","honest","bone","Private by design",
 "No ads.|No tracking.|*No email address.",
 "A statement card with no screenshot: no ads, no tracking, no email address, over a huge faint zero.",
 "Everything in Sealed lives on the phone. There is nothing to sign up to and nothing sold.",
 ["Everything lives on the phone: no ads, no tracking, no email address","£3.99 a month, 7-day free trial, one plan, everything included"],
 sub="Everything you seal lives on your phone. That's the whole policy.",
 ghost=[{"text":"0","x":600,"y":500,"size":820}],cta="Earn the close",**TXT(headMax=96))
post("text-rest-days","Rest days","honest","lime","Kind by design",
 "Rest days|*seal by design.",
 "A statement card with no screenshot: rest days seal by design, over a huge faint Zzz.",
 "Rest is part of the plan, so a scheduled rest day seals without you doing anything. The streak is about keeping your plan, not grinding.",
 ["Scheduled rest days seal by design","One missed day a week can be mended","80% holds the day"],
 sub="Rest is part of the plan. A scheduled rest day keeps the run going.",
 ghost=[{"text":"Zzz","x":330,"y":560,"size":460}],cta="Earn the close",**TXT(headMax=96))

# ── Full bleed ──
post("bleed-gilded","Gilded wax","hook","gold","Beat the plan",
 "Beat the plan.|*It turns gold.",
 "Full-bleed home screen: the seal pressed and gilded, SEALED 21:12, 100%, beat the plan, a five-night sealed streak.",
 "Hitting the plan seals the day. Beating it gilds the wax gold.",
 ["Sealed at 21:12, 100%, beat the plan","A gold ring means the day beat the plan","Sealed streak 5"],
 visuals=fb("home-sealed",[0,.16,1,.735]),topScrim=430,bottomScrim=330,cta="Earn the gold")
post("bleed-ocean","Sealed FX","feature","pact","Sealed FX · wax",
 "Ocean wax.|*Same rules.",
 "Full-bleed home screen with the seal in ocean blue wax, gilded: SEALED 21:12, 100%, beat the plan.",
 "The seal is yours to style. The colour changes; what it takes to earn it does not.",
 ["Ocean is one of 8 wax colours","3 forms: wax, lava, liquid","Sealed at 21:12, 100%, beat the plan"],
 visuals=fb("ocean",[0,.16,1,.735]),topScrim=430,bottomScrim=330,cta="Pick yours")
post("bleed-press","The press","founder","wax","The press",
 "Press and hold.|*The day goes final.",
 "Full-bleed home screen mid press: the crimson wax spreading under the thumb at 96%, hold to seal.",
 "Sealing the day is a physical moment: you hold the wax and it gives, then it sets.",
 ["The day reads 96%, hold to seal","The wax is a Metal shader that responds to touch and tilt","One press a night"],
 visuals=fb("press-06",[0,.16,1,.735]),topScrim=430,bottomScrim=330,cta="Press yours")
post("bleed-wall","The wall","honest","wax","The wall",
 "Every night.|*On the wall.",
 "Full-bleed wall: November's seals in a grid, a gold-ringed day, one missed day, and October below.",
 "The wall keeps every sealed night, gaps included, so progress is something you can see.",
 ["Sealed streak 4, best 11","2 days mended","Gold-ringed days beat the plan","One missed day a week can be mended"],
 visuals=fb("wall",[0,.2,1,.775]),topScrim=460,bottomScrim=330,cta="Build your wall")

# ── Side by side ──
post("versus-risk-sealed","80% holds the day","honest","amber","Two nights",
 "At risk.|*Or sealed.",
 "Side by side home screens: one day at 59% with the streak at risk, push for 80%, and one sealed and gilded at 100%.",
 "The app is honest about where the day stands, so you know exactly what is left to do before you press.",
 ["One day reads 59%, sealed streak at risk, push for 80%","The other is sealed, 100%, beat the plan","80% holds the day"],
 sub="59% and the streak is at risk. Push past 80% and it holds.",
 panels=[row([part("risk",[.06,.32,.94,.85]),part("home-sealed",[.06,.32,.94,.85])],470,h=600)],cta="Hold the day")
post("versus-press","The press","hook","wax","The press",
 "Before.|*After.",
 "Side by side: the seal before the press at 96%, hold to seal, and after it, SEALED and gilded.",
 "One press turns an open day into a sealed one.",
 ["Before: the day reads 96%, hold to seal","After: sealed, 96%, beat the plan","One press a night"],
 sub="One press a night. That's the whole ritual.",
 panels=[row([part("press-01",[.06,.32,.94,.85]),part("press-11",[.06,.32,.94,.85])],470,h=600)],cta="Press yours")
post("versus-base","BASE history","feature","lime","BASE",
 "A week.|*A month.",
 "Side by side BASE history: the week view with 2 of 7 days all hit and sleep hit 7 of 7, and the month view with 8 of 30 and sleep hit 17 of 30.",
 "BASE fills itself from Apple Health, so a week or a month of habits builds up without logging.",
 ["Week: 2 of 7 days all hit, sleep hit 7 of 7, average 8.2 of 6.5 hrs","Month: 8 of 30 days all hit, sleep hit 17 of 30","BASE fills itself from Apple Health"],
 sub="BASE fills itself from Apple Health. No logging, just the record.",
 panels=[row([part("base-week",[.03,.1,.97,.57]),part("base-month",[.03,.1,.97,.57])],470,h=600)],cta="See your week")

# ── Big number ──
post("bignum-sleep","BASE: sleep","feature","lime","BASE · sleep",
 "Last night.|*And why.",
 "A big 88 over the Sleep screen's What made the score list: time asleep, regular bedtime, unbroken sleep, deep and dream sleep, heart at rest.",
 "A score on its own is no use. Sealed shows what made it.",
 ["Sleep score 88, Strong","8h 16m asleep against a 6h 30m target","Bed at 22:07, 27m later than usual"],
 numbers=[{"text":"88","x":52,"y":390,"size":260,"color":LIME,"label":"sleep score · strong"}],
 panels=[fitp([part("sleep",[.03,.37,.97,.73])],720)],cta="Read your night")
post("bignum-pact","The pact: the duel","pact","pact","The pact",
 "Two people.|*One streak.",
 "A big 83–75 over the Pact's head to head: sealed nights 11 to 10, held 9 each, workouts 10 to 9.",
 "The Pact is accountability without shame: the shared streak only moves when you both hold the day.",
 ["Score since day one: 83 to 75","Head to head: sealed nights 11 to 10, held 9 to 9, workouts 10 to 9","The pact streak moves only when both hold the day (80% or more)","The duel is optional and always worded kindly"],
 numbers=[{"text":"83–75","x":52,"y":390,"size":220,"color":PACT,"label":"the score since day one"}],
 panels=[fitp([part("pact",[.03,.765,.97,.997])],730)],cta="Make a pact")
post("bignum-volume","This week","feature","gold","This week",
 "One week.|*Every kilo.",
 "A big 20.0k over the This week tiles: 4 of 5 sealed, 5 workouts, TRAIN 93%, 20.0k kg volume.",
 "The week screen adds it all up, so you can see the work, not just the streak.",
 ["20.0k kg volume this week","4 of 5 days sealed","5 workouts","TRAIN 93%"],
 numbers=[{"text":"20.0k","x":52,"y":390,"size":230,"color":GOLD,"label":"kg lifted this week"}],
 panels=[fitp([part("week",[.03,.262,.97,.53])],720)],cta="See your week")

# ── Spliced / classic ──
post("readiness-next","BASE: readiness","feature","lime","BASE · readiness",
 "Steady.|*So what now?",
 "Two crops joined: Readiness 68, Steady, train as planned, and What to do with it: train, today's session stands; tonight, bed by 21:42 keeps tomorrow steady.",
 "Readiness comes with a next step, not just a number.",
 ["Readiness 68, Steady","Train: today's session stands","Tonight: bed by 21:42 keeps tomorrow steady"],
 panels=[fitp([part("readiness",[.03,.165,.97,.38]),part("readiness",[.03,.75,.97,.915])],440)],cta="Read your morning")
post("day-locked","Sealed days lock","honest","wax","The wall",
 "98% on Thursday.|*Locked for good.",
 "A sealed Thursday opened from the wall: 98%, TRAIN 100%, FUEL 99%, BASE 96%, 55 min, 435 kcal, sealed 21:32.",
 "Every sealed day keeps its numbers, and none of them can be changed afterwards.",
 ["Thursday sealed at 98%","TRAIN 100%, FUEL 99%, BASE 96%","55 min, 435 kcal, sealed 21:32","No retro-edits"],
 panels=[fitp([part("day",[.04,.66,.96,.93])],440)],cta="Earn the close")
post("train-sets","TRAIN: one tap a set","feature","lime","TRAIN",
 "Set done?|*One tap.",
 "Two crops joined: deadlift sets of 140 kg × 5 ticked off, and the workout done card: every set kept, locked 11:16.",
 "Logging a workout is a tap a set, and the session locks when you finish.",
 ["Deadlift 140 kg × 5, ticked","10 of 10 sets, 100% earned","Locked at 11:16"],
 panels=[fitp([part("train-locked",[.03,.385,.97,.49]),part("train-midway",[.03,.53,.97,.78])],440)],cta="Tick a set")
post("tape","Progress: measurements","feature","bone","Progress",
 "Log the tape.|*Weight, waist, the lot.",
 "The Progress measurements list: height, weight, body fat, BMI, chest, waist and hips, each with a Log button.",
 "Measurements sit with the rest of your progress, logged when you choose.",
 ["Measurements in Progress: height, weight, body fat, BMI, chest, waist, hips","Each logged with one tap","Everything lives on the phone"],
 panels=[fitp([part("tape",[.03,.33,.97,.93])],440)],cta="See your progress")

ids=[p["id"] for p in posts];assert len(set(ids))==len(ids)
spec={"brandFrom":"posts.json","sources":"sources","out":"2026-12-recut","posts":posts}
json.dump(spec,open(sys.argv[1],"w"),indent=1,ensure_ascii=False)
print(len(posts))
