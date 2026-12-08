"""LinkedIn, December 2026: overseas B2B lead generation. Posted 2:30 PM IST (9:00 AM UK, 1:00 PM UAE)."""
import math
from vg import *

POSTS = []


def add(**k):
    POSTS.append(dict(platform="linkedin", time="14:30 IST", **k))


# ------------------------------------------------------------------ LI 1: Dec 9 (Wed) offshore extension, light
def tzrow(city, start, end, color, label):
    # 24h strip 06:00 to 24:00 -> 18h across 820px
    x0 = (start - 6) / 18 * 820
    w = (end - start) / 18 * 820
    return f'''<div class="flex ac" style="gap:20px;margin-top:22px"><div style="width:150px;font:800 24px Inter;color:#0B1636">{city}</div>
<div style="position:relative;flex:1;height:54px;border-radius:14px;background:#EEF2F9"><div style="position:absolute;left:{x0:.0f}px;width:{w:.0f}px;top:0;bottom:0;border-radius:14px;background:{color};display:flex;align-items:center;padding-left:16px;font:700 18px Inter;color:#fff">{label}</div></div></div>'''


add(id="li_1209_extension_team", date="2026-12-09", fmt="Single image", keyword="",
    slides=[doc("light", f'''
<div class="abs" style="left:64px;right:64px;top:190px">
 <h1 style="font-size:96px">Your offshore team<br>should feel like<br>{hl('part of yours.')}</h1>
</div>
<div class="abs card" style="left:64px;right:64px;top:600px;padding:34px 40px 40px">
 <div class="flex ac jb"><b style="font:800 28px Inter;color:#0B1636">A working day, in your local time</b><span class="pill" style="background:#F08A1E1f;color:#d4700a">{ico('users',22,'#d4700a')} Shared hours</span></div>
 <div style="position:relative">
  {tzrow('UK', 9, 17.5, '#1C60C4', '09:00 – 17:30')}
  {tzrow('UAE', 9, 18, '#3B82F6', '09:00 – 18:00')}
  {tzrow('India team', 7.5, 16.5, '#F08A1E', 'Overlapping hours')}
  <div style="position:absolute;left:{170+ (9-6)/18*820:.0f}px;width:{(16.5-9)/18*820:.0f}px;top:12px;bottom:-12px;border:3px dashed #0B1636;border-radius:18px;opacity:.35"></div>
 </div>
</div>
<div class="abs flex" style="left:64px;right:64px;top:1080px;gap:18px">
 {''.join(f'<div class="card flex ac" style="flex:1;gap:14px;padding:20px 22px;border-radius:22px;font:700 22px/1.2 Inter;color:#0B1636">{ico(i,30,c)}<span>{t}</span></div>' for i,t,c in [("calendar","Weekly progress updates","#1C60C4"),("chat","Transparent communication","#F08A1E"),("zap","Fast project kick-off","#1C60C4")])}
</div>
''', tag="Global delivery")],
    alt="Working-hours chart showing the UK, UAE and an India-based team with overlapping shared hours, plus three cards: weekly progress updates, transparent communication, fast project kick-off. Headline: Your offshore team should feel like part of yours.",
    caption="""Most offshore software projects don't fail because of code. They fail because of distance: unclear priorities, slow replies and surprises at the end.

A good offshore team should feel like part of yours. In practice, that means:

→ Shared working hours for live questions and quick decisions
→ Weekly progress updates you don't have to chase
→ One clear point of contact who understands your business
→ Visibility into what's done, what's next and what's blocked
→ Quality checks throughout, not just at the end

At Vgenerix, our India-based engineering teams work with organisations worldwide on web applications, mobile apps, custom SaaS and AI automation, with dedicated teams, fixed-scope projects or on-demand support.

Planning a build for 2027? Book a free consultation call with our team: https://www.vgenerix.com/

#SoftwareDevelopment #OffshoreDevelopment #DedicatedTeam #ProductEngineering #GlobalDelivery""")

# ------------------------------------------------------------------ LI 2: Dec 11 (Fri) carousel: 4 questions, light + navy panel
def q_page(n, q, body, illo, page):
    return doc("light", f'''
<div class="abs" style="left:64px;right:64px;top:180px;height:560px;border-radius:40px;background:linear-gradient(150deg,#0B1636,#163a85);overflow:hidden;box-shadow:0 30px 70px rgba(11,22,54,.25)">
 <div style="position:absolute;inset:0;background-image:linear-gradient(rgba(255,255,255,.05) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.05) 1px,transparent 1px);background-size:48px 48px"></div>
 <div class="abs" style="left:36px;top:30px;font:800 26px Inter;color:#FFB547;letter-spacing:.1em">QUESTION {n} / 4</div>
 {illo}
</div>
<div class="abs" style="left:64px;right:64px;top:790px">
 <h1 style="font-size:70px">{q}</h1>
 <p class="b" style="margin-top:28px">{body}</p>
</div>''', page=page, total=6, tag="Partner checklist")


sticky = "".join(f'<div class="abs" style="left:{x}px;top:{y}px;width:170px;height:150px;background:{c};border-radius:8px;transform:rotate({r}deg);box-shadow:0 12px 24px rgba(0,0,0,.25);padding:16px;font:700 19px/1.3 Inter;color:#0B1636">{t}</div>'
                 for x, y, c, r, t in [(70, 110, "#FFE08A", -5, "Who uses it?"), (270, 140, "#FFC48A", 3, "Current workflow"), (470, 100, "#BFD7FF", -2, "Systems to connect"), (670, 150, "#FFE08A", 4, "Must-have for v1"), (180, 320, "#BFD7FF", 2, "Risks"), (400, 330, "#FFC48A", -4, "Success looks like…"), (630, 330, "#FFE08A", 3, "Budget & timeline")])
team = "".join(f'<div class="abs glass" style="left:{x}px;top:{y}px;width:250px;padding:20px;color:#fff;text-align:center"><div style="display:flex;justify-content:center">{avatar(l,c,64)}</div><div style="font:800 22px Inter;margin-top:12px">{r}</div><div style="font:500 17px Inter;color:#C5D2EE;margin-top:4px">{s}</div></div>'
               for x, y, l, c, r, s in [(50, 110, "P", "#F08A1E", "Project lead", "Your main contact"), (330, 90, "D", "#3B82F6", "UI/UX designer", "Flows & screens"), (610, 110, "E", "#1C60C4", "Engineers", "Web · mobile · cloud"), (330, 320, "Q", "#16a34a", "QA", "Testing throughout")])
sprint = f'''<div class="abs" style="left:50px;top:100px;right:50px;display:flex;gap:18px">
{''.join(f'<div class="glass" style="flex:1;padding:18px;border-radius:22px"><div style="font:800 20px Inter;color:#fff;margin-bottom:14px">{h}</div>' + ''.join(f'<div style="background:rgba(255,255,255,.12);border-radius:12px;padding:14px;margin-top:10px">{bar(120,10,"rgba(255,255,255,.5)")}{bar(70,10,c,6,"margin-top:8px")}</div>' for c in cs) + '</div>' for h,cs in [("To do",["#FFB547","#3B82F6"]),("In progress",["#3B82F6","#FFB547","#3B82F6"]),("Review",["#FFB547"]),("Done ✓",["#22c55e","#22c55e","#22c55e"])])}
</div>'''
after = f'''<div class="abs" style="left:70px;right:70px;top:230px;height:4px;background:rgba(255,255,255,.25)"></div>
{''.join(f'<div class="abs" style="left:{x}px;top:190px;text-align:center;width:200px"><div style="width:84px;height:84px;margin:0 auto;border-radius:50%;background:{c};display:flex;align-items:center;justify-content:center;box-shadow:0 0 0 10px rgba(255,255,255,.08)">{ico(i,38,"#fff")}</div><div style="font:800 22px Inter;color:#fff;margin-top:18px">{t}</div><div style="font:500 17px Inter;color:#C5D2EE;margin-top:6px">{s}</div></div>' for x,c,i,t,s in [(-10,"#F08A1E","zap","Launch","Go live"),(240,"#1C60C4","activity","Monitor","Watch & fix"),(490,"#1C60C4","refresh","Enhance","New features"),(740,"#16a34a","shield","Support","Long-term")])}'''

add(id="li_1211_partner_questions", date="2026-12-11", fmt="Document carousel (6 pages, PDF)", keyword="",
    slides=[
        doc("light", f'''
<div class="abs" style="left:64px;right:64px;top:230px">
 <div style="font:800 28px Inter;color:#F08A1E;letter-spacing:.1em">FOR CTOs, FOUNDERS & OPERATIONS LEADERS</div>
 <h1 style="font-size:112px;margin-top:28px">Choosing a<br>software partner?<br>Ask these<br>{hl('4 questions.')}</h1>
</div>
<div class="abs" style="left:64px;right:64px;top:1000px;display:flex;gap:14px">{''.join(f'<div style="flex:1;height:120px;border-radius:24px;background:{"#0B1636" if i==0 else "#fff"};box-shadow:0 14px 30px rgba(11,22,54,.1);display:flex;align-items:center;justify-content:center;font:800 54px \'Inter Display\';color:{"#FFB547" if i==0 else "#1C60C4"}">Q{i+1}</div>' for i in range(4))}</div>
''', page=1, total=6, tag="Partner checklist"),
        q_page(1, "How will you understand our business before you build?", "Look for a discovery step: goals, users, workflows and systems mapped before estimates are final.", sticky, 2),
        q_page(2, "Who exactly will work on our product?", "Ask for the roles, not just a headcount: a project lead, designers, engineers and QA you can talk to.", team, 3),
        q_page(3, "How will we see progress every week?", "Agree on sprint planning, demos and written updates up front, so progress is visible rather than assumed.", sprint, 4),
        q_page(4, "What happens after launch?", "Software keeps evolving. Ask about maintenance, enhancements, bug fixes and long-term support.", after, 5),
        doc("blue", f'''
<div class="abs" style="left:64px;right:64px;top:250px">
 <h1 style="font-size:104px">Ask us all four.</h1>
 <p class="b" style="margin-top:36px;font-size:38px;color:#dbe6ff;max-width:880px">Vgenerix builds web apps, mobile apps, custom SaaS and AI automation for organisations worldwide, with India-based engineering and global delivery.</p>
</div>
<div class="abs" style="left:64px;top:860px;display:flex;flex-direction:column;gap:24px">{arrow_btn('Book a free consultation call')}<div style="font:700 30px Inter;color:#fff;margin-left:6px">vgenerix.com</div></div>
''', page=6, total=6, tag="Free consultation")],
    alt="Document carousel: Choosing a software partner? Ask these 4 questions. 1 How will you understand our business before you build? 2 Who exactly will work on our product? 3 How will we see progress every week? 4 What happens after launch? Final page: book a free consultation call at vgenerix.com.",
    caption="""Choosing a software development partner is one of the riskiest decisions in a digital project.

Before you compare rates, ask these 4 questions:

1️⃣ How will you understand our business before you build?
A good partner runs discovery: goals, users, workflows and integrations come first.

2️⃣ Who exactly will work on our product?
Roles matter more than headcount. You should know your project lead, designers, engineers and QA.

3️⃣ How will we see progress every week?
Sprint planning, demos and written updates should be agreed before kick-off.

4️⃣ What happens after launch?
Maintenance, enhancements and support decide whether the product keeps delivering value.

If a partner can't answer these clearly, keep looking.

We're happy to answer all four. Book a free consultation call with Vgenerix: https://www.vgenerix.com/

Save this for your next vendor evaluation. 📌

#SoftwareDevelopment #CTO #VendorSelection #ProductEngineering #DigitalTransformation""")

# ------------------------------------------------------------------ LI 3: Dec 14 (Mon) legacy modernisation, dark
old = f'''<div style="width:420px;background:#c0c0c0;border:3px solid #fff;border-right-color:#555;border-bottom-color:#555;font:700 17px 'Courier New',monospace;color:#000">
<div style="background:linear-gradient(90deg,#000080,#1084d0);color:#fff;padding:8px 12px;font:700 17px Inter">ORDERS_SYS v2.3 (2009)</div>
<div style="padding:16px;line-height:1.9">CUST_ID: [______]<br>ITEM_CD: [______]<br>QTY: [___] <span style="background:#fff;padding:0 6px">F3=SAVE</span><br><span style="color:#a00">ERR 0x1F: TIMEOUT</span></div></div>'''
new = f'''<div class="card" style="width:440px;padding:26px">
<div class="flex ac jb"><b style="font:800 24px Inter;color:#0B1636">Orders</b><span class="pill" style="background:#22c55e22;color:#16a34a;font-size:16px">● Synced with ERP</span></div>
<div class="flex" style="gap:12px;margin-top:18px">{''.join(f'<div style="flex:1;background:#F4F7FC;border-radius:14px;padding:14px"><div style="font:600 15px Inter;color:#55617D">{a}</div><div style="font:800 30px \'Inter Display\';color:{c}">{b}</div></div>' for a,b,c in [("Open","126","#0B1636"),("Shipped","342","#1C60C4"),("Delayed","4","#F08A1E")])}</div>
{''.join(f'<div class="flex ac jb" style="margin-top:12px;padding:12px;border-radius:12px;background:#F4F7FC">{bar(150,12,"#d5deee")}<span class="pill" style="background:{c}22;color:{c};font-size:15px">{t}</span></div>' for t,c in [("Approved","#16a34a"),("Packing","#1C60C4")])}
<div style="margin-top:14px;font:600 16px Inter;color:#55617D">Works on desktop, tablet & mobile</div></div>'''
add(id="li_1214_modernisation", date="2026-12-14", fmt="Single image", keyword="",
    slides=[doc("dark", f'''
<div class="abs" style="left:64px;top:220px;transform:rotate(-4deg);filter:grayscale(.2)">{old}</div>
<div class="abs" style="left:490px;top:290px">{ico('arrow',70,'#FFB547',2.6)}</div>
<div class="abs" style="right:64px;top:190px;transform:rotate(3deg)">{new}</div>
<div class="abs glass" style="left:64px;right:64px;top:640px;padding:24px 30px;display:flex;align-items:center;gap:18px;color:#fff">
 {''.join(f'<div style="flex:1"><div style="font:800 18px Inter;color:#FFB547;letter-spacing:.08em">PHASE {i+1}</div><div style="font:800 23px Inter;margin-top:6px">{t}</div><div style="margin-top:10px;height:10px;border-radius:10px;background:{"linear-gradient(90deg,#3B82F6,#FFB547)" if i<2 else "rgba(255,255,255,.18)"}"></div></div>' for i,t in enumerate(["Assess & map","Rebuild core flows","Migrate & retire"]))}
</div>
<div class="abs" style="left:64px;right:64px;top:820px">
 <h1 style="font-size:92px">Modernise the app.<br>{hl('Keep the business','o')}<br>{hl('running.','o')}</h1>
 <p class="b" style="margin-top:30px;max-width:900px">Replace legacy systems in stages, not with one risky big switch.</p>
</div>
''', tag="Modernisation")],
    alt="An old grey legacy order system screen with an error, an arrow to a modern synced orders dashboard, and a three-phase timeline: assess and map, rebuild core flows, migrate and retire. Headline: Modernise the app. Keep the business running.",
    caption=""""We know the system is outdated, but we can't afford to stop the business to replace it."

We hear this often from operations and IT leaders, and it's a fair concern.

Legacy modernisation doesn't have to be one risky big switch. A phased approach usually works better:

1. Assess & map: document workflows, data, integrations and the pain points that matter most
2. Rebuild core flows first: start with the processes that create the most friction
3. Migrate & retire: move data and users in stages, then switch off the old system with confidence

The result is a modern web or mobile application that fits how your teams work today and can integrate with your ERP, CRM and other systems.

Vgenerix helps organisations worldwide modernise and scale their business applications.

Have a legacy application slowing you down? Start with a free consultation call: https://www.vgenerix.com/

#LegacyModernization #ApplicationModernization #DigitalTransformation #EnterpriseSoftware #Manufacturing""")

# ------------------------------------------------------------------ LI 4: Dec 16 (Wed) engagement models, blue
models = [
    ("users", "Dedicated team", "For ongoing product development and growing roadmaps.", ["Dedicated developers", "Agile sprints", "Weekly updates"]),
    ("target", "Fixed-scope project", "For clearly defined websites, portals and business apps.", ["Defined milestones", "Predictable timeline", "QA included"]),
    ("clock", "On-demand support", "For enhancements, maintenance, fixes and consulting.", ["Flexible hours", "Bug fixes", "Transparent reporting"]),
]
cards = "".join(f'''<div class="card" style="padding:30px 34px;display:flex;gap:26px;align-items:center;{"transform:translateX(40px)" if i==1 else ""}">
<div style="width:96px;height:96px;border-radius:28px;background:{"#F08A1E" if i==1 else "#1C60C4"};display:flex;align-items:center;justify-content:center;flex:none">{ico(ic,48,"#fff")}</div>
<div style="flex:1"><div style="font:800 36px 'Inter Display';letter-spacing:-.02em;color:#0B1636">{t}</div><div style="font:500 22px/1.35 Inter;color:#55617D;margin-top:6px">{d}</div>
<div class="flex" style="gap:10px;margin-top:14px;flex-wrap:wrap">{''.join(f'<span class="pill" style="background:#EEF2F9;color:#0B1636;font-size:17px">{ico("check",18,"#16a34a",3)} {x}</span>' for x in xs)}</div></div></div>''' for i, (ic, t, d, xs) in enumerate(models))
add(id="li_1216_engagement_models", date="2026-12-16", fmt="Single image", keyword="",
    slides=[doc("blue", f'''
<div class="abs" style="left:64px;right:64px;top:190px">
 <h1 style="font-size:94px">3 ways to build<br>with {hl('Vgenerix','w')}</h1>
</div>
<div class="abs" style="left:64px;right:104px;top:450px;display:flex;flex-direction:column;gap:26px">{cards}</div>
<div class="abs" style="left:64px;top:1150px;font:700 28px Inter;color:#fff">Not sure which fits? Book a free consultation call.</div>
''', tag="Engagement models")],
    alt="Three cards describing Vgenerix engagement models: dedicated team, fixed-scope project and on-demand support, each with key features. Headline: 3 ways to build with Vgenerix.",
    caption="""Not every project needs the same kind of development partner.

Here are 3 ways organisations work with Vgenerix:

🔹 Dedicated team
For ongoing product development and growing roadmaps. Dedicated developers, agile sprint planning and weekly progress updates.

🔸 Fixed-scope project
For clearly defined websites, portals and business applications. Defined milestones, a predictable timeline, a fixed project cost and QA.

🔹 On-demand support
For enhancements, maintenance, bug fixes and technical consulting. Flexible hours with transparent reporting.

The right model depends on your scope, internal capabilities and delivery timeline, and it can change as your product grows.

Not sure which fits your project? Book a free consultation call and we'll help you decide: https://www.vgenerix.com/

#DedicatedDevelopmentTeam #SoftwareOutsourcing #CustomSoftwareDevelopment #TechnologyPartner #GlobalDelivery""")

# ------------------------------------------------------------------ LI 5: Dec 18 (Fri) carousel: AI automation in operations, editorial flow light
def flow_node(x, y, icon, label, c="#1C60C4", w=250, dark=False):
    bg = "#0B1636" if dark else "#fff"
    tc = "#fff" if dark else "#0B1636"
    return f'<div class="abs" style="left:{x}px;top:{y}px;width:{w}px;padding:20px;border-radius:24px;background:{bg};box-shadow:0 20px 44px rgba(11,22,54,.14);display:flex;gap:14px;align-items:center;font:800 21px/1.2 Inter;color:{tc}"><div style="width:54px;height:54px;border-radius:16px;background:{c}1f;display:flex;align-items:center;justify-content:center;flex:none">{ico(icon,28,c)}</div>{label}</div>'


def conn(path):
    return f'<svg class="abs" style="left:0;top:0;overflow:visible" width="952" height="520"><path d="{path}" fill="none" stroke="#F08A1E" stroke-width="4" stroke-dasharray="10 10" stroke-linecap="round"/></svg>'


def ai_page(n, title, body, nodes, page):
    return doc("light", f'''
<div class="abs" style="left:64px;right:64px;top:220px;height:520px">{nodes}</div>
<div class="abs" style="left:64px;right:64px;top:800px">
 <div style="font:800 26px Inter;color:#F08A1E;letter-spacing:.1em">AUTOMATION AREA {n} / 4</div>
 <h1 style="font-size:78px;margin-top:16px">{title}</h1>
 <p class="b" style="margin-top:28px">{body}</p>
</div>''', page=page, total=6, tag="AI in operations")


n1 = conn("M250 120 C 330 120, 330 260, 400 260 M250 340 C 330 340, 330 260, 400 260 M650 260 C 720 260, 720 120, 760 120 M650 260 C 720 260, 720 400, 760 400") + \
    flow_node(0, 60, "file", "Invoices & POs<br>(PDF, email)", "#F08A1E") + flow_node(0, 300, "mail", "Delivery notes", "#F08A1E") + \
    flow_node(400, 200, "cpu", "AI extracts<br>& validates", "#FFB547", 250, True) + \
    flow_node(700, 60, "layers", "ERP / accounts", "#1C60C4", 250) + flow_node(700, 340, "users", "Exceptions to<br>your team", "#1C60C4", 250)
n2 = conn("M250 260 L 400 260 M650 260 C 720 260, 720 90, 760 90 M650 260 L 760 260 M650 260 C 720 260, 720 430, 760 430") + \
    flow_node(0, 200, "mail", "Shared inbox:<br>customers & suppliers", "#F08A1E") + flow_node(400, 200, "cpu", "AI classifies<br>& drafts", "#FFB547", 250, True) + \
    flow_node(700, 30, "truck", "Order status", "#1C60C4", 250) + flow_node(700, 200, "settings", "Service request", "#1C60C4", 250) + flow_node(700, 370, "rupee", "Billing query", "#1C60C4", 250)
n3 = conn("M250 90 C 330 90, 330 260, 400 260 M250 260 L 400 260 M250 430 C 330 430, 330 260, 400 260 M650 260 L 700 260") + \
    flow_node(0, 30, "box", "Production data", "#F08A1E") + flow_node(0, 200, "truck", "Orders & dispatch", "#F08A1E") + flow_node(0, 370, "bar", "Sales & CRM", "#F08A1E") + \
    flow_node(400, 200, "cpu", "AI writes the<br>daily summary", "#FFB547", 250, True) + \
    f'<div class="abs card" style="left:700px;top:110px;width:252px;padding:22px"><b style="font:800 20px Inter;color:#0B1636">Daily ops brief</b>{bar(200,10,"#d5deee",6,"margin-top:14px")}{bar(170,10,"#d5deee",6,"margin-top:10px")}{bar(190,10,"#F08A1E66",6,"margin-top:10px")}<div style="margin-top:16px;height:90px;display:flex;align-items:flex-end;gap:8px">{"".join(f"<div style=\'flex:1;height:{h}%;border-radius:6px;background:#1C60C4\'></div>" for h in [50,70,45,85,60])}</div></div>'
n4 = conn("M250 130 C 330 130, 330 260, 400 260 M250 390 C 330 390, 330 260, 400 260 M650 260 L 700 260") + \
    flow_node(0, 70, "file", "Manuals & SOPs", "#F08A1E") + flow_node(0, 330, "layers", "Specs & past<br>tickets", "#F08A1E") + \
    flow_node(400, 200, "search", "AI knowledge<br>assistant", "#FFB547", 250, True) + \
    f'<div class="abs" style="left:700px;top:90px;width:252px;display:flex;flex-direction:column;gap:12px">{bubble("What torque spec for line 3 valve?",True,252)}{bubble("Per SOP-114, section 4.2: … <b>(source linked)</b>",False,252)}</div>'

add(id="li_1218_ai_operations", date="2026-12-18", fmt="Document carousel (6 pages, PDF)", keyword="",
    slides=[
        doc("light", f'''
<div class="abs" style="left:64px;right:64px;top:230px">
 <div style="font:800 28px Inter;color:#F08A1E;letter-spacing:.1em">FOR MANUFACTURERS & OPERATIONS TEAMS</div>
 <h1 style="font-size:108px;margin-top:28px">Where AI automation<br>pays off {hl('first')}</h1>
 <p class="b" style="margin-top:34px;max-width:860px">Four practical starting points. No robots, no hype: just less manual work.</p>
</div>
<div class="abs" style="left:64px;right:64px;top:880px;height:300px">
 {conn("M200 90 L 330 90 M560 90 L 690 90").replace('width="952" height="520"','width="952" height="200"')}
 <div class="abs card" style="left:0;top:30px;width:200px;height:120px;display:flex;align-items:center;justify-content:center;font:800 24px Inter;color:#55617D">Manual work</div>
 <div class="abs" style="left:330px;top:30px;width:230px;height:120px;border-radius:28px;background:#0B1636;display:flex;align-items:center;justify-content:center;gap:12px;font:800 26px Inter;color:#fff">{ico('cpu',34,'#FFB547')} AI layer</div>
 <div class="abs card" style="left:690px;top:30px;width:262px;height:120px;display:flex;align-items:center;justify-content:center;font:800 24px Inter;color:#1C60C4">Time back</div>
</div>
''', page=1, total=6, tag="AI in operations"),
        ai_page(1, "Document processing", "Invoices, purchase orders and delivery notes become structured data in your ERP, with exceptions routed to people.", n1, 2),
        ai_page(2, "Inbox triage", "Customer and supplier emails are classified, routed and drafted, so teams answer faster.", n2, 3),
        ai_page(3, "Operational reporting", "Daily summaries are generated from production, dispatch and sales data, instead of compiled by hand.", n3, 4),
        ai_page(4, "Knowledge access", "Teams ask questions in plain language and get answers from manuals and SOPs, with the source linked.", n4, 5),
        doc("orange", f'''
<div class="abs" style="left:64px;right:64px;top:240px">
 <h1 style="font-size:100px">Start with one<br>workflow.<br>Prove the value.</h1>
 <p class="b" style="margin-top:36px;color:#fff;font-size:38px;max-width:880px">Vgenerix designs and builds AI and automation solutions that fit your existing systems.</p>
</div>
<div class="abs" style="left:64px;top:900px;display:flex;flex-direction:column;gap:24px">{arrow_btn('Book a free consultation call','nv')}<div style="font:700 30px Inter;color:#fff;margin-left:6px">vgenerix.com</div></div>
''', page=6, total=6, tag="Free consultation")],
    alt="Document carousel: Where AI automation pays off first. 1 Document processing, 2 Inbox triage, 3 Operational reporting, 4 Knowledge access, each shown as a simple workflow diagram. Final page: Start with one workflow, book a free consultation call.",
    caption="""Everyone is talking about AI. Fewer teams know where to start.

In operations-heavy businesses, and in manufacturing especially, AI automation tends to pay off first in four places:

📄 Document processing
Invoices, purchase orders and delivery notes turned into structured data, with exceptions routed to people.

📥 Inbox triage
Customer and supplier emails classified, routed and drafted for faster replies.

📊 Operational reporting
Daily summaries generated from production, dispatch and sales data.

🔎 Knowledge access
Teams asking plain-language questions of manuals and SOPs, with the source linked.

Our advice: start with one well-defined workflow, prove the value, then scale.

Vgenerix builds AI and automation solutions that integrate with the systems you already use. Want to find your best first use case? Book a free consultation call: https://www.vgenerix.com/

#AIAutomation #Manufacturing #OperationsExcellence #DigitalTransformation #GenerativeAI""")

# ------------------------------------------------------------------ LI 6: Dec 21 (Mon) dealer portal, light
portal = f'''<div style="display:flex;height:100%">
<div style="width:170px;background:#0B1636;padding:22px 16px;display:flex;flex-direction:column;gap:16px">{''.join(f'<div class="flex ac" style="gap:10px;font:700 16px Inter;color:{"#fff" if i==1 else "#8fa3cc"};{"background:rgba(255,255,255,.1);border-radius:10px;padding:8px" if i==1 else "padding:8px"}">{ico(ic,18,"#FFB547" if i==1 else "#8fa3cc")}{t}</div>' for i,(ic,t) in enumerate([("box","Catalogue"),("list","My orders"),("truck","Dispatch"),("file","Invoices"),("chat","Support")]))}</div>
<div style="flex:1;padding:24px;background:#F8FAFD">
 <div class="flex ac jb"><b style="font:800 24px Inter;color:#0B1636">My orders</b><span class="pill" style="background:#F08A1E;color:#fff;font-size:16px">+ New order</span></div>
 <div style="margin-top:16px;background:#fff;border-radius:16px;box-shadow:0 4px 14px rgba(11,22,54,.06);overflow:hidden">
 <div class="flex" style="padding:12px 16px;font:700 14px Inter;color:#8a96ad;border-bottom:1px solid #eef2f9"><span style="width:110px">Order</span><span style="flex:1">Items</span><span style="width:130px">Status</span></div>
 {''.join(f'<div class="flex ac" style="padding:14px 16px;border-bottom:1px solid #f1f4fa;font:600 16px Inter;color:#0B1636"><span style="width:110px">{o}</span><span style="flex:1">{bar(w,10,"#d5deee")}</span><span style="width:130px"><span class="pill" style="background:{c}22;color:{c};font-size:14px;padding:6px 12px">{s}</span></span></div>' for o,w,s,c in [("#D-2291",160,"Dispatched","#1C60C4"),("#D-2288",120,"In production","#d97706"),("#D-2284",180,"Delivered","#16a34a"),("#D-2279",140,"Delivered","#16a34a")])}
 </div>
 <div class="flex" style="gap:14px;margin-top:16px">{''.join(f'<div style="flex:1;background:#fff;border-radius:14px;padding:14px;box-shadow:0 4px 14px rgba(11,22,54,.06)"><div style="font:600 14px Inter;color:#8a96ad">{a}</div><div style="font:800 26px \'Inter Display\';color:{c}">{b}</div></div>' for a,b,c in [("Stock: SKU-A12","In stock","#16a34a"),("Credit limit","Available","#1C60C4")])}</div>
</div></div>'''
add(id="li_1221_dealer_portal", date="2026-12-21", fmt="Single image", keyword="",
    slides=[doc("light", f'''
<div class="abs" style="left:64px;right:64px;top:180px">
 <h1 style="font-size:94px">Give your dealers<br>a {hl('portal')}, not a<br>phone number.</h1>
</div>
<div class="abs" style="left:64px;top:560px;transform:perspective(1600px) rotateY(-6deg) rotateX(3deg);transform-origin:left">{browser(portal, 860, 540, "dealers.yourcompany.com")}</div>
<div class="abs" style="right:50px;top:520px;transform:rotate(4deg)">{notif('bell','Order #D-2291 dispatched','Dealer notified automatically','#F08A1E',380)}</div>
<div class="abs" style="left:64px;right:64px;top:1150px"><p class="b" style="font-size:30px">Orders, stock, dispatch and invoices in one self-service place.</p></div>
''', tag="Manufacturing")],
    alt="A conceptual dealer portal in a browser showing a catalogue menu, order list with dispatched, in production and delivered statuses, stock availability and credit limit, with a dispatch notification. Headline: Give your dealers a portal, not a phone number.",
    caption="""How do your dealers and distributors place orders today?

For many manufacturers, the answer is still phone calls, emails, spreadsheets and WhatsApp messages. That means:

→ Sales teams re-typing orders into the ERP
→ Constant "where is my order?" calls
→ Stock and pricing questions answered by hand
→ Little visibility into what each dealer is buying

A dealer or distributor portal gives partners a self-service way to:
✔ Browse the catalogue and check availability
✔ Place and track orders
✔ Download invoices and documents
✔ Raise service or support requests

Connected to your ERP or CRM, it can reduce manual work for your team while giving dealers a better experience.

Vgenerix designs and builds web portals and integrations for manufacturers and businesses worldwide.

Exploring a dealer, supplier or customer portal? Book a free consultation call: https://www.vgenerix.com/

#Manufacturing #DealerPortal #B2BPortal #ERPIntegration #DigitalTransformation""")

# ------------------------------------------------------------------ LI 7: Dec 23 (Wed) Q1 roadmap, orange
add(id="li_1223_q1_roadmap", date="2026-12-23", fmt="Single image", keyword="",
    slides=[doc("orange", f'''
<div class="abs" style="left:64px;top:200px;display:flex;gap:18px">
 {''.join(f'<div style="width:190px;height:240px;border-radius:30px;background:#0B1636;display:flex;align-items:center;justify-content:center;font:800 190px/1 \'Inter Display\';color:#fff;letter-spacing:-.05em;box-shadow:0 30px 60px rgba(0,0,0,.25);position:relative">{d}<div style="position:absolute;left:0;right:0;top:50%;height:3px;background:#071131"></div></div>' for d in "09")}
 <div style="align-self:flex-end;font:800 44px 'Inter Display';color:#fff;margin-left:10px;margin-bottom:20px">days<br>to Q1 2027</div>
</div>
<div class="abs" style="left:64px;right:64px;top:510px">
 <h1 style="font-size:98px">Is your 2027<br>{hl('roadmap','n','#FFFFFF')} ready?</h1>
</div>
<div class="abs card" style="left:64px;top:800px;width:600px;padding:30px 34px;transform:rotate(-2deg)">
 <b style="font:800 26px Inter;color:#0B1636">Q1 readiness check</b>
 {''.join(f'<div class="flex ac" style="gap:14px;margin-top:16px;font:600 23px Inter;color:#0B1636"><div style="width:34px;height:34px;border-radius:10px;{"background:#16a34a" if d else "border:3px solid #cbd5e1"};display:flex;align-items:center;justify-content:center;flex:none">{ico("check",22,"#fff",3) if d else ""}</div>{t}</div>' for t,d in [("Priorities agreed",True),("Scope defined",True),("Delivery team in place",False),("Kick-off date set",False)])}
</div>
<div class="abs" style="right:64px;top:880px;width:320px"><p class="b" style="color:#fff;font-size:32px">Missing a tick? Let's plan it together, free.</p></div>
<div class="abs" style="right:64px;bottom:118px">{arrow_btn('Book a call','nv')}</div>
''', tag="Plan 2027")],
    alt="Flip-clock style countdown reading 09 days to Q1 2027 and a Q1 readiness checklist with two items ticked and two open. Headline: Is your 2027 roadmap ready?",
    caption="""Q1 2027 starts in 9 days. Is your roadmap ready to be built?

Many teams start January with clear priorities but no delivery capacity in place, and lose the first quarter to hiring and onboarding.

A quick Q1 readiness check:
☑ Are priorities agreed with stakeholders?
☑ Is the scope for the first release defined?
☐ Is the delivery team in place?
☐ Is there a kick-off date?

If the last two are still open, now is the right time to line up a partner.

Vgenerix offers dedicated engineering teams, fixed-scope projects and on-demand support for web apps, mobile apps, SaaS and AI automation, with fast project kick-off.

Use the quiet week to plan. Book a free consultation call: https://www.vgenerix.com/

Season's greetings from the Vgenerix team. 🎄

#ProductRoadmap #Planning2027 #SoftwareDevelopment #DigitalTransformation #TechLeadership""")

# ------------------------------------------------------------------ LI 8: Dec 28 (Mon) carousel: SaaS decisions, dark glass
def saas_page(n, title, body, illo, page):
    return doc("dark", f'''
<div class="abs" style="left:64px;right:64px;top:190px;display:flex;align-items:center;gap:22px">
 <div style="width:92px;height:92px;border-radius:50%;border:3px solid #FFB547;display:flex;align-items:center;justify-content:center;font:800 40px 'Inter Display';color:#FFB547;flex:none">{n}</div>
 <h1 style="font-size:72px">{title}</h1>
</div>
<div class="abs" style="left:64px;right:64px;top:340px;height:560px">{illo}</div>
<div class="abs" style="left:64px;right:64px;top:960px"><p class="b" style="font-size:36px">{body}</p></div>
''', page=page, total=6, tag="SaaS engineering")


t1 = f'''<div class="abs glass" style="left:0;top:40px;width:440px;padding:28px;color:#fff"><b style="font:800 24px Inter">Shared database</b><div style="font:500 18px Inter;color:#C5D2EE;margin-top:6px">tenant_id on every row</div>
<div style="margin-top:22px;display:grid;grid-template-columns:repeat(3,1fr);gap:10px">{''.join(f'<div style="height:44px;border-radius:10px;background:{c}"></div>' for c in ["#3B82F6","#F08A1E","#22c55e"]*3)}</div></div>
<div class="abs" style="left:476px;top:180px;font:800 34px Inter;color:#C5D2EE">or</div>
<div class="abs glass" style="right:0;top:40px;width:420px;padding:28px;color:#fff"><b style="font:800 24px Inter">Database per tenant</b><div style="font:500 18px Inter;color:#C5D2EE;margin-top:6px">stronger isolation</div>
<div class="flex" style="gap:14px;margin-top:22px">{''.join(f'<div style="flex:1;height:150px;border-radius:16px;border:3px solid {c};display:flex;align-items:center;justify-content:center">{ico("layers",40,c)}</div>' for c in ["#3B82F6","#F08A1E","#22c55e"])}</div></div>
<div class="abs" style="left:0;right:0;top:400px;text-align:center;font:700 24px Inter;color:#FFB547">Affects cost, compliance, performance & migrations</div>'''
t2 = f'''<div class="abs glass" style="left:60px;right:60px;top:30px;padding:30px;color:#fff">
<div class="flex" style="padding-bottom:16px;border-bottom:1px solid rgba(255,255,255,.15);font:700 20px Inter;color:#C5D2EE"><span style="flex:1.4">Permission</span>{''.join(f'<span style="flex:1;text-align:center">{r}</span>' for r in ["Owner","Admin","Member","Viewer"])}</div>
{''.join(f'<div class="flex ac" style="padding:16px 0;border-bottom:1px solid rgba(255,255,255,.08);font:600 21px Inter"><span style="flex:1.4">{p}</span>' + ''.join(f'<span style="flex:1;display:flex;justify-content:center">{ico("check",28,"#22c55e",3) if v else ico("lock",24,"rgba(255,255,255,.35)")}</span>' for v in vs) + '</div>' for p,vs in [("Manage billing",[1,0,0,0]),("Invite users",[1,1,0,0]),("Edit records",[1,1,1,0]),("View reports",[1,1,1,1])])}
</div>'''
t3 = f'''<div class="abs" style="left:0;right:0;top:40px;display:flex;gap:20px">{''.join(f'<div class="{"card" if i==1 else "glass"}" style="flex:1;padding:28px;{"transform:translateY(-20px)" if i==1 else ""};color:{"#0B1636" if i==1 else "#fff"}"><b style="font:800 26px Inter">{n}</b><div style="font:800 46px \'Inter Display\';margin-top:14px;color:{"#1C60C4" if i==1 else "#fff"}">{p}</div><div style="margin-top:18px;display:flex;flex-direction:column;gap:12px">' + ''.join(f'<div class="flex ac" style="gap:10px;font:600 19px Inter">{ico("check",20,"#22c55e",3)} {f}</div>' for f in fs) + '</div></div>' for i,(n,p,fs) in enumerate([("Starter","$",["Core features","3 users"]),("Growth","$$",["Integrations","Unlimited users","Usage-based add-ons"]),("Enterprise","Custom",["SSO","Dedicated support"])]))}</div>
<div class="abs" style="left:0;right:0;top:450px;text-align:center;font:700 24px Inter;color:#FFB547">Trials · upgrades · proration · invoices · tax</div>'''
hub = "".join(f'<div class="abs glass" style="left:{430+330*math.cos(math.radians(a))-95:.0f}px;top:{250+200*math.sin(math.radians(a))-36:.0f}px;width:190px;padding:14px;display:flex;gap:10px;align-items:center;justify-content:center;color:#fff;font:800 20px Inter">{ico(i,24,"#FFB547")}{t}</div>' for a, i, t in [(-90, "layers", "ERP"), (-30, "users", "CRM"), (30, "rupee", "Payments"), (90, "mail", "Email"), (150, "bar", "Analytics"), (210, "lock", "SSO")])
t4 = f'''<svg class="abs" style="left:0;top:0" width="952" height="560">{''.join(f'<line x1="430" y1="250" x2="{430+330*math.cos(math.radians(a)):.0f}" y2="{250+200*math.sin(math.radians(a)):.0f}" stroke="rgba(255,181,71,.5)" stroke-width="3" stroke-dasharray="8 8"/>' for a in [-90,-30,30,90,150,210])}</svg>
<div class="abs" style="left:330px;top:190px;width:200px;height:120px;border-radius:30px;background:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;box-shadow:0 0 0 14px rgba(255,255,255,.06)"><div style="font:800 26px Inter;color:#0B1636">Your SaaS</div><div style="font:700 18px Inter;color:#1C60C4;margin-top:4px">Public API</div></div>{hub}'''

add(id="li_1228_saas_decisions", date="2026-12-28", fmt="Document carousel (6 pages, PDF)", keyword="",
    slides=[
        doc("dark", f'''
<div class="abs" style="left:64px;right:64px;top:230px">
 <div style="font:800 28px Inter;color:#FFB547;letter-spacing:.1em">FOR FOUNDERS & PRODUCT LEADERS</div>
 <h1 style="font-size:110px;margin-top:28px">Building a SaaS<br>product in 2027?<br>Decide these<br>{hl('4 things early.','o')}</h1>
</div>
<div class="abs" style="left:64px;right:64px;top:1040px;display:flex;gap:14px;flex-wrap:wrap">{''.join(f'<span class="pill" style="background:rgba(255,255,255,.1);border:1.5px solid rgba(255,255,255,.18);color:#fff;font-size:23px;padding:14px 22px">{t}</span>' for t in ["Tenancy","Roles","Billing","Integrations"])}</div>
''', page=1, total=6, tag="SaaS engineering"),
        saas_page(1, "Tenancy model", "Shared or isolated data affects cost, security reviews, performance and how easily you can scale.", t1, 2),
        saas_page(2, "Roles & permissions", "Design roles early. Adding them to a live product later means touching every screen and API.", t2, 3),
        saas_page(3, "Billing & plans", "Plans, trials, upgrades and invoicing shape your data model, so build them in from the start.", t3, 4),
        saas_page(4, "Integrations & APIs", "Customers will expect your product to connect with their tools. An API-first design keeps that door open.", t4, 5),
        doc("blue", f'''
<div class="abs" style="left:64px;right:64px;top:250px">
 <h1 style="font-size:100px">Get the foundations<br>right, then scale.</h1>
 <p class="b" style="margin-top:36px;font-size:38px;color:#dbe6ff;max-width:880px">Vgenerix helps founders and product teams plan, design and build custom SaaS on scalable cloud architecture.</p>
</div>
<div class="abs" style="left:64px;top:880px;display:flex;flex-direction:column;gap:24px">{arrow_btn('Book a free consultation call')}<div style="font:700 30px Inter;color:#fff;margin-left:6px">vgenerix.com</div></div>
''', page=6, total=6, tag="Free consultation")],
    alt="Document carousel: Building a SaaS product in 2027? Decide these 4 things early: tenancy model, roles and permissions, billing and plans, integrations and APIs, each with a diagram. Final page: book a free consultation call.",
    caption="""Many SaaS products are hard to scale because of decisions made, or skipped, in the first few months.

If you're building a SaaS product in 2027, decide these 4 things early:

1️⃣ Tenancy model
Shared database or isolated per customer? It affects cost, security reviews, performance and migrations.

2️⃣ Roles & permissions
Owners, admins, members, viewers. Retrofitting access control into a live product is painful.

3️⃣ Billing & plans
Trials, upgrades, usage add-ons and invoicing shape your data model. Don't bolt them on later.

4️⃣ Integrations & APIs
Your customers will want to connect your product to their ERP, CRM and other tools. API-first keeps that door open.

None of this means over-engineering version one. It means making deliberate choices so you don't have to rebuild later.

Vgenerix helps founders and product teams plan, design and build custom SaaS. Book a free consultation call: https://www.vgenerix.com/

#SaaS #SaaSDevelopment #ProductStrategy #SoftwareArchitecture #Startups""")

# ------------------------------------------------------------------ LI 9: Dec 30 (Wed) global delivery, dark
dots = ""
import random
random.seed(7)
# abstract dotted world: simple ellipse-masked dot grid
for gx in range(0, 952, 22):
    for gy in range(0, 520, 22):
        dx, dy = (gx - 476) / 476, (gy - 260) / 260
        if dx * dx + dy * dy < 1 and random.random() < 0.42:
            dots += f'<circle cx="{gx}" cy="{gy}" r="3.2" fill="rgba(255,255,255,.22)"/>'
india = (640, 300)
targets = [(250, 160), (420, 120), (560, 250), (860, 360), (180, 300), (760, 140)]
arcs = "".join(f'<path d="M{india[0]} {india[1]} Q {(india[0]+x)/2} {min(india[1],y)-120} {x} {y}" fill="none" stroke="#FFB547" stroke-width="3" stroke-dasharray="8 8" opacity=".85"/><circle cx="{x}" cy="{y}" r="9" fill="#3B82F6"/><circle cx="{x}" cy="{y}" r="20" fill="none" stroke="#3B82F6" stroke-opacity=".5" stroke-width="2"/>' for x, y in targets)
add(id="li_1230_global_delivery", date="2026-12-30", fmt="Single image", keyword="",
    slides=[doc("dark", f'''
<div class="abs" style="left:64px;top:180px;width:952px;height:520px">
 <svg width="952" height="520">{dots}{arcs}<circle cx="{india[0]}" cy="{india[1]}" r="16" fill="#F08A1E"/><circle cx="{india[0]}" cy="{india[1]}" r="34" fill="none" stroke="#F08A1E" stroke-width="3"/></svg>
 <div class="abs glass" style="left:{india[0]-60}px;top:{india[1]+50}px;padding:12px 18px;color:#fff;font:800 20px Inter;white-space:nowrap">India-based engineering</div>
 <div class="abs glass" style="left:40px;top:430px;padding:12px 18px;color:#fff;font:800 20px Inter">{ico('globe',22,'#3B82F6')} Your team, anywhere</div>
</div>
<div class="abs" style="left:64px;right:64px;top:760px">
 <h1 style="font-size:100px">Built in India.<br>{hl('Delivered worldwide.','o')}</h1>
 <p class="b" style="margin-top:30px;max-width:920px">Web apps, mobile apps, SaaS and AI automation, with transparent communication across time zones.</p>
</div>
<div class="abs" style="left:64px;bottom:118px">{arrow_btn('Book a free consultation call')}</div>
''', tag="Global delivery")],
    alt="Dotted world map with dashed arcs connecting an India-based engineering hub to client locations around the world. Headline: Built in India. Delivered worldwide. Call to action: book a free consultation call.",
    caption="""Built in India. Delivered worldwide. 🌍

As 2026 closes, thank you to everyone who has followed, commented on and shared our posts this year.

Vgenerix is a digital solutions and technology partner for manufacturers and organisations around the world. We help teams:

→ Plan and validate new digital products
→ Design intuitive UI/UX
→ Build web applications, mobile apps and custom SaaS
→ Automate workflows with AI
→ Modernise and support existing applications

What we focus on: dedicated engineering teams, fast project kick-off, transparent communication, business-driven development and long-term support.

If 2027 is the year you build, modernise or automate, let's talk. Book a free consultation call: https://www.vgenerix.com/

Wishing you a successful New Year. 🎉

#GlobalDelivery #SoftwareDevelopment #DigitalTransformation #AIAutomation #TechnologyPartner""")
