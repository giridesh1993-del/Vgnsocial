"""Instagram, December 2026: India-wide local lead generation. Posted 7:30 PM IST."""
from vg import *

POSTS = []
TAGS_BASE = "#SmallBusinessIndia #DigitalIndia #Vgenerix"


def add(**k):
    POSTS.append(dict(platform="instagram", time="19:30 IST", **k))


# ------------------------------------------------------------------ IG 1: Dec 10 (Thu) website, dark
site = f'''
<div style="padding:26px 30px">
 <div class="flex ac jb"><div class="flex ac" style="gap:12px">{avatar('Y','#F08A1E',40)}<b style="font:800 22px Inter;color:#0B1636">Your Store</b></div>
 <div class="flex" style="gap:18px">{bar(70,12)}{bar(70,12)}{bar(70,12)}</div></div>
 <div style="margin-top:26px;border-radius:20px;height:180px;background:linear-gradient(120deg,#1C60C4,#3B82F6);padding:28px;position:relative;overflow:hidden">
  <div style="font:800 34px/1.05 'Inter Display';color:#fff;letter-spacing:-.03em">Open 24×7.<br>Online.</div>
  <div style="margin-top:18px;display:inline-block;background:#F08A1E;color:#fff;font:800 18px Inter;padding:12px 22px;border-radius:999px">Order now</div>
  <div style="position:absolute;right:-40px;top:-40px;width:220px;height:220px;border-radius:50%;background:rgba(255,255,255,.12)"></div>
 </div>
 <div class="flex" style="gap:18px;margin-top:22px">
  {''.join(f'<div style="flex:1;border-radius:16px;background:#F4F7FC;padding:14px"><div style="height:70px;border-radius:12px;background:{c}"></div>{bar(110,12,"#d5deee",6,"margin-top:12px")}{bar(70,12,"#F08A1E55",6,"margin-top:8px")}</div>' for c in ["#ffd9b0","#cfe0ff","#ffe7c4"])}
 </div>
</div>'''
add(id="ig_1210_website", date="2026-12-10", fmt="Single image", keyword="WEB",
    slides=[doc("dark", f'''
<div class="abs" style="left:100px;top:190px;transform:rotate(-2deg) scale(.86);transform-origin:top left">{browser(site, 700, 500, "yourstore.in")}</div>
<div class="abs glass" style="right:80px;top:180px;padding:14px 22px;display:flex;gap:12px;align-items:center;color:#fff;font:800 28px Inter;transform:rotate(3deg)"><span class="emo">🌙</span> 11:47 PM</div>
<div class="abs" style="right:60px;top:400px;transform:rotate(2deg)">{notif('bell','New enquiry received','"Do you deliver to my area?"','#F08A1E',420)}</div>
<div class="abs" style="left:64px;top:560px;transform:rotate(-1.5deg)">{notif('check','Order placed · 2:15 AM','Paid online · ₹1,240','#22c55e',400)}</div>
<div class="abs" style="left:64px;right:64px;top:720px">
 <h1 style="font-size:98px">Your shop closes<br>at 9 PM. {hl('Your website','o')}<br>doesn't.</h1>
</div>
<div class="abs" style="left:64px;top:1095px;width:560px"><p class="b" style="font-size:30px">A fast, mobile-friendly website keeps taking enquiries and orders while you sleep.</p></div>
<div class="abs" style="right:64px;top:1110px">{arrow_btn("DM “WEB”")}</div>
''', tag="Web development")],
    alt="Illustration of a store website on a laptop at 11:47 PM with notifications for a new enquiry and an online order. Headline: Your shop closes at 9 PM. Your website doesn't. Call to action: DM WEB.",
    caption="""Your shop closes at 9 PM. Your website doesn't. 🌙

Most customers search for a business on their phone first, often late at night. If they can't find you, or your page is slow and confusing, they move on to the next result.

A good business website:
✅ Shows your products, prices and timings clearly
✅ Takes enquiries, bookings or orders at any hour
✅ Loads fast and works well on mobile
✅ Builds trust before the customer even calls you

Vgenerix designs and builds websites for businesses across India: shops, clinics, coaching centres, manufacturers, service providers and more.

👉 DM us "WEB" and we'll set up a FREE consultation call to plan your website.
🌐 Or enquire at vgenerix.com (link in bio)

#WebsiteDevelopment #WebDesignIndia #SmallBusinessIndia #BusinessWebsite #DigitalIndia #LocalBusiness #Vgenerix""")

# ------------------------------------------------------------------ IG 2: Dec 12 (Sat) app carousel, light
app_screen = f'''<div style="padding:58px 20px 20px">
<div class="flex ac jb"><b style="font:800 22px Inter;color:#0B1636">Hi, Priya 👋</b>{avatar('P','#1C60C4',38)}</div>
<div style="margin-top:16px;border-radius:18px;background:linear-gradient(120deg,#F08A1E,#FFB547);padding:18px;color:#fff"><div style="font:700 14px Inter;opacity:.9">YOUR REWARDS</div><div style="font:800 30px 'Inter Display'">240 pts</div></div>
<div style="margin-top:16px;font:800 17px Inter;color:#0B1636">Order again</div>
{''.join(f'<div class="flex ac jb" style="margin-top:10px;background:#fff;border-radius:14px;padding:12px"><div class="flex ac" style="gap:10px"><div style="width:42px;height:42px;border-radius:10px;background:{c}"></div><div>{bar(90,10,"#d5deee")}{bar(54,10,"#e8edf6",6,"margin-top:6px")}</div></div><span style="font:800 13px Inter;color:#fff;background:#1C60C4;padding:8px 12px;border-radius:999px">Reorder</span></div>' for c in ["#ffd9b0","#cfe0ff","#d7f5e3"])}
<div style="margin-top:14px;border-radius:14px;background:#0B1636;color:#fff;font:800 16px Inter;padding:14px;text-align:center">Book a slot →</div>
</div>'''


def ig2_inner(n, title, body, illo, page):
    return doc("light", f'''
<div class="abs" style="left:64px;right:64px;top:190px;height:560px;border-radius:40px;background:linear-gradient(160deg,#ffffff,#eef3fb);box-shadow:0 30px 70px rgba(11,22,54,.10);overflow:hidden">{illo}</div>
<div class="abs" style="left:64px;right:64px;top:800px">
 <div style="font:800 34px Inter;color:#F08A1E;letter-spacing:.06em">SIGN {n}</div>
 <h1 style="font-size:78px;margin-top:16px">{title}</h1>
 <p class="b" style="margin-top:28px">{body}</p>
</div>''', page=page, total=6, tag="Mobile apps")


reorder = f'''<div class="abs" style="left:70px;top:70px;transform:rotate(-3deg)"><div class="card" style="width:430px;padding:26px">
<div style="font:800 24px Inter;color:#0B1636">Orders · Mrs. Iyer</div>
{''.join(f'<div class="flex ac jb" style="margin-top:16px;padding:14px 0;border-top:1px solid #edf1f8"><span style="font:600 20px Inter;color:#55617D">{d}</span><span class="pill" style="background:#1C60C41a;color:#1C60C4">Same order</span></div>' for d in ["2 Dec","25 Nov","18 Nov","11 Nov"])}
</div></div>
<div class="abs" style="right:70px;top:150px;transform:rotate(4deg)">{phone('<div style="padding:70px 18px"><div style="font:800 20px Inter;color:#0B1636">Your usual?</div><div style="margin-top:14px;background:#fff;border-radius:14px;padding:14px;box-shadow:0 4px 12px rgba(0,0,0,.06)">'+bar(120,12,"#d5deee")+bar(80,12,"#e8edf6",6,"margin-top:8px")+'</div><div style="margin-top:16px;background:#F08A1E;color:#fff;border-radius:999px;padding:14px;text-align:center;font:800 17px Inter">Reorder in 1 tap</div></div>',260,470)}</div>'''

chats = f'''<div class="abs" style="left:60px;top:60px;width:430px;display:flex;flex-direction:column;gap:12px;transform:rotate(-2deg)">
{bubble("Bhaiya, Saturday 5 baje slot hai?")}{bubble("Kal ka appointment cancel karna hai 🙏")}{bubble("Price kya hai haircut + spa?")}{bubble("Hello?? Reply please")}
<div class="flex ac" style="gap:10px;margin-top:6px;color:#e5484d;font:800 20px Inter">{ico('phone',24,'#e5484d')} 3 missed calls</div></div>
<div class="abs" style="left:500px;top:250px">{ico('arrow',70,'#F08A1E',2.6)}</div>
<div class="abs card" style="right:60px;top:110px;width:330px;padding:24px;transform:rotate(3deg)">
<div class="flex ac" style="gap:10px;font:800 22px Inter;color:#0B1636">{ico('calendar',28,'#1C60C4')} Sat, 13 Dec</div>
{''.join(f'<div style="margin-top:12px;padding:14px;border-radius:14px;font:700 19px Inter;{s}">{t}</div>' for t,s in [("4:00 PM · Booked","background:#eef2f9;color:#8a96ad"),("5:00 PM · Available ✓","background:#1C60C4;color:#fff"),("6:00 PM · Available","background:#eef2f9;color:#0B1636")])}
</div>'''

stamps = f'''<div class="abs card" style="left:110px;top:90px;width:640px;padding:34px;transform:rotate(-3deg);background:linear-gradient(135deg,#0B1636,#1C3F8F);color:#fff">
<div class="flex jb ac"><b style="font:800 30px 'Inter Display'">Loyalty card</b><span class="pill" style="background:#F08A1E;color:#fff">7 / 10</span></div>
<div style="display:grid;grid-template-columns:repeat(5,1fr);gap:16px;margin-top:28px">
{''.join(f'<div style="height:80px;border-radius:50%;width:80px;display:flex;align-items:center;justify-content:center;{"background:#F08A1E" if i<7 else "border:3px dashed rgba(255,255,255,.35)"}">{ico("star",34,"#fff") if i<7 else ""}</div>' for i in range(10))}
</div><div style="margin-top:22px;font:600 20px Inter;color:#C5D2EE">3 more visits for a free reward</div></div>
<div class="abs" style="right:90px;bottom:60px;transform:rotate(4deg)">{notif('gift','Reward unlocked 🎉','Sent automatically in the app','#F08A1E',400)}</div>'''

tracker = f'''<div class="abs card" style="left:70px;top:70px;width:560px;padding:28px;transform:rotate(-2deg)">
<div class="flex ac jb"><b style="font:800 24px Inter;color:#0B1636">Today's deliveries</b><span style="font:700 18px Inter;color:#8a96ad">Live</span></div>
{''.join(f'<div class="flex ac jb" style="margin-top:14px;padding:14px;border-radius:14px;background:#F4F7FC"><div class="flex ac" style="gap:12px">{avatar(a,c,40)}<span style="font:700 19px Inter;color:#0B1636">{n}</span></div><span class="pill" style="background:{sc}22;color:{sc};font-size:17px">{s}</span></div>' for a,c,n,s,sc in [("R","#1C60C4","Ravi · 6 drops","On the way","#1C60C4"),("S","#F08A1E","Sunil · 4 drops","Delivered","#16a34a"),("A","#0B1636","Amit · 5 drops","Loading","#d97706")])}
</div>
<div class="abs" style="right:80px;top:200px;width:300px;height:300px;transform:rotate(6deg);background:#fffbe8;border-radius:10px;box-shadow:0 20px 40px rgba(0,0,0,.12);padding:26px;font:600 20px/1.9 'Inter';color:#8a7a4a;text-decoration:line-through">Ravi – 6<br>Sunil – 4??<br>Amit – call<br>Pending: 3</div>'''

add(id="ig_1212_app_signs", date="2026-12-12", fmt="Carousel (6)", keyword="APP",
    slides=[
        doc("light", f'''
<div class="abs" style="right:50px;top:200px;transform:rotate(5deg)">{phone(app_screen,350,700)}</div>
<div class="abs" style="left:64px;top:330px;transform:rotate(-4deg)">{notif('bell','Your order is ready!','Pick up anytime','#F08A1E',360)}</div>
<div class="abs" style="left:64px;top:620px;width:620px">
 <div style="font:800 30px Inter;color:#F08A1E;letter-spacing:.06em">SWIPE →</div>
 <h1 style="font-size:86px;margin-top:18px">4 signs<br>your business<br>needs<br>{hl('its own app')}</h1>
</div>''', page=1, total=6, tag="Mobile apps"),
        ig2_inner(1, "Customers order<br>again and again", "Let regulars reorder in one tap instead of calling or messaging every week.", reorder, 2),
        ig2_inner(2, "Bookings live on<br>calls and WhatsApp", "An app shows free slots, takes bookings and sends reminders on its own.", chats, 3),
        ig2_inner(3, "Offers and loyalty<br>are run by hand", "Digital loyalty cards and offers bring customers back without paper or registers.", stamps, 4),
        ig2_inner(4, "Your team tracks<br>work on paper", "Staff, deliveries and service visits in one place, live on your phone.", tracker, 5),
        doc("orange", f'''
<div class="abs" style="left:64px;right:64px;top:230px">
 <h1 style="font-size:116px">Ticked even<br>one sign?</h1>
 <p class="b" style="margin-top:36px;color:#fff;font-size:38px;max-width:820px">Let's plan your app together on a <b>free consultation call</b>. Android, iOS or both.</p>
</div>
<div class="abs" style="left:64px;top:820px;display:flex;flex-direction:column;gap:22px">
 {arrow_btn('DM us “APP”','nv')}
 <div style="font:700 30px Inter;color:#fff;margin-left:6px">or enquire at vgenerix.com</div>
</div>
<div class="abs" style="right:-40px;bottom:120px;transform:rotate(-12deg);opacity:.9">{phone('<div style="padding:70px 18px;font:800 22px Inter;color:#0B1636">Your app<br><span style="color:#F08A1E">coming soon</span></div>',240,440)}</div>
''', page=6, total=6, tag="Free consultation")],
    alt="Carousel: 4 signs your business needs its own app. 1 customers reorder often, 2 bookings come through calls and WhatsApp, 3 loyalty and offers are run by hand, 4 the team tracks work on paper. Final slide: DM APP for a free consultation call.",
    caption="""Does your business need its own app? Here are 4 signs 👇

1️⃣ Customers order from you again and again
2️⃣ Bookings come in through calls and WhatsApp
3️⃣ Offers and loyalty are tracked by hand
4️⃣ Your team tracks deliveries or work on paper

If even one of these sounds familiar, an app can save time for you and make life easier for your customers.

Vgenerix builds Android, iOS and cross-platform apps for businesses across India, from restaurants, salons and clinics to distributors and service companies.

📲 DM us "APP" to book a FREE consultation call. We'll help you work out what your app needs (and what it doesn't).
🌐 vgenerix.com (link in bio)

Save this post for later and share it with a business owner friend.

#MobileAppDevelopment #AppDevelopmentIndia #SmallBusinessIndia #StartupIndia #AndroidApp #iOSApp #Vgenerix""")

# ------------------------------------------------------------------ IG 3: Dec 15 (Tue) payment reminders, blue
wa = f'''<div style="height:84px;background:#0B1636;padding:40px 18px 0;display:flex;align-items:center;gap:10px;color:#fff;font:800 17px Inter">{avatar('V','#F08A1E',34)} Your Business <span style="font:600 12px Inter;color:#8fb0ff;margin-left:auto">auto</span></div>
<div style="padding:16px 14px;display:flex;flex-direction:column;gap:12px;background:#ECE5DD;height:100%">
{bubble("Hi Ramesh ji 🙏 Invoice #1042 for ₹12,500 is due tomorrow.<br><b style='color:#1C60C4'>Pay securely here →</b>", True, 240, "10:00 AM ✓✓")}
{bubble("Paid. Thanks for the reminder!", False, 220, "10:06 AM")}
{bubble("Payment received ✅ Receipt sent to your email.", True, 240, "10:06 AM ✓✓")}
</div>'''
add(id="ig_1215_payment_reminders", date="2026-12-15", fmt="Single image", keyword="AUTO",
    slides=[doc("blue", f'''
<div class="abs" style="left:64px;top:200px;width:950px">
 <h1 style="font-size:100px">Still sending<br>payment reminders<br>{hl('one by one?','w')}</h1>
</div>
<div class="abs" style="right:80px;top:620px;transform:rotate(4deg)">{phone(wa,360,600)}</div>
<div class="abs glass" style="left:64px;top:660px;width:520px;padding:30px;color:#fff">
 <div class="flex ac jb"><b style="font:800 30px Inter">Auto-reminders</b>{toggle(True,96)}</div>
 <div style="margin-top:22px;display:flex;flex-direction:column;gap:14px;font:600 24px Inter;color:#dbe6ff">
  <div class="flex ac" style="gap:12px">{ico('check',26,'#FFB547',3)} 3 days before due date</div>
  <div class="flex ac" style="gap:12px">{ico('check',26,'#FFB547',3)} On the due date</div>
  <div class="flex ac" style="gap:12px">{ico('check',26,'#FFB547',3)} Payment link included</div>
 </div>
</div>
<div class="abs" style="left:64px;top:1010px;width:520px"><p class="b" style="color:#dbe6ff;font-size:31px">Polite, automatic WhatsApp reminders that get you paid on time.</p></div>
<div class="abs" style="left:64px;bottom:118px">{arrow_btn('DM “AUTO”')}</div>
''', tag="AI automation")],
    alt="A phone showing an automatic WhatsApp payment reminder with a payment link and a 'paid' reply, beside an Auto-reminders toggle switched on. Headline: Still sending payment reminders one by one?",
    caption="""Still sending payment reminders one by one? 😓

Chasing payments takes hours every month, and it can feel awkward too.

With WhatsApp automation you can:
💬 Send polite reminders before and on the due date
🔗 Add a payment link so customers can pay in seconds
✅ Confirm payment and send the receipt automatically
📊 See who has paid and who hasn't, in one view

You stay professional, your customers get a gentle nudge, and you get your time back.

Vgenerix builds AI and WhatsApp automation for businesses across India.

👉 DM "AUTO" for a FREE consultation call and we'll map out what you could automate first.
🌐 vgenerix.com (link in bio)

#WhatsAppAutomation #BusinessAutomation #AIAutomation #SmallBusinessIndia #MSME #DigitalIndia #Vgenerix""")

# ------------------------------------------------------------------ IG 4: Dec 17 (Thu) custom software, light
messy = f'''
<div class="abs" style="left:70px;top:230px;width:300px;height:360px;background:#fbf3df;border-radius:12px;transform:rotate(-8deg);box-shadow:0 20px 40px rgba(0,0,0,.12);padding:26px;background-image:repeating-linear-gradient(#fbf3df 0 38px,#e4d6b3 38px 40px)">
<div style="font:800 24px Inter;color:#8a6d2e">STOCK REGISTER</div><div style="font:500 20px/40px 'Inter';color:#8a7a4a;margin-top:10px">Rice 25kg – 14<br>Oil 1L – ??<br>Sugar – 8 (check)<br>Dal – 21</div></div>
<div class="abs card" style="left:220px;top:380px;width:330px;padding:0;overflow:hidden;transform:rotate(5deg)">
<div style="background:#16a34a;color:#fff;font:800 18px Inter;padding:12px 16px">orders_final_v3 (2).xlsx</div>
<div style="display:grid;grid-template-columns:repeat(4,1fr)">{''.join(f'<div style="height:38px;border:1px solid #e5e9f0;{"background:#fde68a" if i in (6,13) else ""}"></div>' for i in range(24))}</div></div>
<div class="abs" style="left:120px;top:640px;transform:rotate(-3deg)">{bubble("Bhai, aaj ka stock kitna hai?? 😩",False,330)}</div>
<div class="abs" style="left:560px;top:420px">{ico('arrow',88,'#F08A1E',2.6)}</div>
<div class="abs card" style="right:60px;top:240px;width:380px;padding:28px;transform:rotate(2deg)">
 <div class="flex ac jb"><b style="font:800 24px Inter;color:#0B1636">Today</b><span class="pill" style="background:#22c55e22;color:#16a34a;font-size:16px">● Live</span></div>
 <div class="flex" style="gap:14px;margin-top:20px">
  <div style="flex:1;background:#F4F7FC;border-radius:16px;padding:16px"><div style="font:600 16px Inter;color:#55617D">Orders</div><div style="font:800 40px 'Inter Display';color:#0B1636">48</div></div>
  <div style="flex:1;background:#F4F7FC;border-radius:16px;padding:16px"><div style="font:600 16px Inter;color:#55617D">Low stock</div><div style="font:800 40px 'Inter Display';color:#F08A1E">3</div></div></div>
 <div style="margin-top:18px;height:120px;display:flex;align-items:flex-end;gap:12px">{''.join(f'<div style="flex:1;height:{h}%;border-radius:8px 8px 4px 4px;background:{"#F08A1E" if i==5 else "#1C60C4"}"></div>' for i,h in enumerate([40,62,50,78,66,92,70]))}</div>
 <div style="margin-top:16px;display:flex;flex-direction:column;gap:10px">{''.join(f'<div class="flex ac jb" style="font:600 17px Inter;color:#55617D">{a}<b style="color:#0B1636">{b}</b></div>' for a,b in [("Stock","Synced"),("Staff","6 on duty"),("Payments","Updated")])}</div>
</div>'''
add(id="ig_1217_custom_software", date="2026-12-17", fmt="Single image", keyword="SOFT",
    slides=[doc("light", f'''{messy}
<div class="abs" style="left:64px;right:64px;top:820px">
 <h1 style="font-size:96px">Registers, Excel,<br>WhatsApp groups…<br>{hl('or one software?')}</h1>
 <p class="b" style="margin-top:30px;max-width:900px">Custom software built around how your business actually works.</p>
</div>
''', tag="Custom software")],
    alt="Illustration of a paper stock register, a messy spreadsheet and a WhatsApp message turning into one clean live business dashboard. Headline: Registers, Excel, WhatsApp groups… or one software?",
    caption="""Registers. Excel sheets. WhatsApp groups. Sound familiar? 📒📊💬

When business data sits in five places, you spend your day searching instead of growing.

Custom software can bring it into one place:
📦 Stock and inventory, always up to date
🧾 Orders, billing and payments together
👥 Staff, tasks and attendance
📈 A simple dashboard on your phone or laptop

Unlike off-the-shelf tools, custom software fits YOUR workflow, not the other way round.

Vgenerix builds custom software and web applications for shops, distributors, manufacturers and service businesses across India.

👉 DM "SOFT" to book a FREE consultation call
🌐 vgenerix.com (link in bio)

#CustomSoftware #SoftwareDevelopment #InventoryManagement #MSME #SmallBusinessIndia #ManufacturingIndia #Vgenerix""")

# ------------------------------------------------------------------ IG 5: Dec 19 (Sat) process carousel, dark steps
def step_slide(k, title, body, illo, page):
    prog = "".join(f'<div style="flex:1;height:8px;border-radius:8px;background:{"#F08A1E" if i<=k else "rgba(255,255,255,.18)"}"></div>' for i in range(1, 5))
    return doc("dark", f'''
<div class="abs" style="left:64px;right:64px;top:180px;display:flex;gap:12px">{prog}</div>
<div class="abs" style="left:64px;top:230px;font:800 300px/1 'Inter Display';letter-spacing:-.06em;color:transparent;-webkit-text-stroke:3px rgba(255,255,255,.22)">0{k}</div>
<div class="abs" style="right:64px;top:250px;width:560px;height:520px">{illo}</div>
<div class="abs" style="left:64px;right:64px;top:820px">
 <div style="font:800 28px Inter;color:#FFB547;letter-spacing:.1em">STEP {k} OF 4</div>
 <h1 style="font-size:92px;margin-top:18px">{title}</h1>
 <p class="b" style="margin-top:28px;max-width:900px">{body}</p>
</div>''', page=page, total=6, tag="How we work")


s1 = f'''<div class="glass abs" style="left:0;top:40px;width:540px;padding:28px;color:#fff">
<div class="flex ac" style="gap:14px">{avatar('Y','#F08A1E',58)}<div><b style="font:800 24px Inter">You</b><div style="font:500 18px Inter;color:#C5D2EE">Business owner</div></div><div style="margin-left:auto;display:flex;gap:8px">{''.join(f'<div style="width:6px;height:{h}px;border-radius:6px;background:#FFB547"></div>' for h in [14,28,20,36,18,30,12])}</div></div>
<div style="margin-top:22px;font:500 22px/1.45 Inter;color:#dbe6ff">"We get 50 enquiries a week on WhatsApp and lose track of half of them."</div></div>
<div class="glass abs" style="left:60px;top:300px;width:480px;padding:28px;color:#fff">
<div class="flex ac" style="gap:14px">{avatar('V','#1C60C4',58)}<div><b style="font:800 24px Inter">Vgenerix</b><div style="font:500 18px Inter;color:#C5D2EE">Free consultation</div></div></div>
<div style="margin-top:18px;display:flex;gap:10px;flex-wrap:wrap">{''.join(f'<span class="pill" style="background:rgba(255,255,255,.12);color:#fff;font-size:19px">{t}</span>' for t in ["Lead tracker","WhatsApp bot","Follow-ups"])}</div></div>'''
s2 = f'''<div class="abs card" style="left:0;top:30px;width:300px;height:440px;padding:20px;transform:rotate(-5deg)">{bar(160,18,"#0B1636")}{bar(220,110,"#eef3fb",14,"margin-top:18px")}{bar(240,14,"#d5deee",8,"margin-top:18px")}{bar(180,14,"#d5deee",8,"margin-top:10px")}{bar(240,54,"#F08A1E",14,"margin-top:24px")}{bar(240,54,"#eef3fb",14,"margin-top:12px")}</div>
<div class="abs card" style="left:250px;top:80px;width:300px;height:440px;padding:20px;transform:rotate(4deg)">{bar(120,18,"#0B1636")}{''.join(bar(260,62,"#eef3fb",14,"margin-top:16px") for _ in range(4))}{bar(260,50,"#1C60C4",14,"margin-top:16px")}</div>
<div class="abs glass" style="left:120px;top:0;padding:12px 20px;color:#fff;font:700 20px Inter;display:flex;gap:10px;align-items:center">{ico('pen',22,'#FFB547')} Wireframes → Design</div>'''
s3 = f'''<div class="abs glass" style="left:0;top:20px;width:540px;padding:30px;color:#fff">
<div class="flex jb ac"><b style="font:800 26px Inter">Progress update</b><span class="pill" style="background:#22c55e33;color:#86efac;font-size:18px">On track</span></div>
{''.join(f'<div style="margin-top:22px"><div class="flex jb" style="font:600 20px Inter;color:#dbe6ff">{a}<span>{b}%</span></div><div style="margin-top:10px;height:12px;border-radius:12px;background:rgba(255,255,255,.12)"><div style="width:{b}%;height:100%;border-radius:12px;background:linear-gradient(90deg,#3B82F6,#FFB547)"></div></div></div>' for a,b in [("Screens",100),("Backend & APIs",80),("Testing",55)])}
</div>
<div class="abs glass" style="left:40px;top:370px;width:500px;padding:22px 26px;color:#fff;display:flex;gap:16px;align-items:center">{ico('shield',36,'#FFB547')}<div><b style="font:800 22px Inter">Tested at every stage</b><div style="font:500 18px Inter;color:#C5D2EE">Bugs caught before your customers find them</div></div></div>'''
s4 = f'''<div class="abs" style="left:150px;top:0;transform:rotate(4deg)">{phone('<div style="padding:80px 20px;text-align:center"><div style="font:800 50px Inter" class="emo">🚀</div><div style="font:800 26px Inter;color:#0B1636;margin-top:14px">You\'re live!</div><div style="margin-top:18px">'+bar(170,12,"#d5deee",6,"margin:0 auto")+bar(120,12,"#e8edf6",6,"margin:8px auto 0")+'</div><div style="margin-top:28px;background:#F08A1E;color:#fff;border-radius:999px;padding:14px;font:800 17px Inter">Open app</div></div>',290,520)}</div>
<div class="abs glass" style="left:0;top:330px;padding:20px 24px;color:#fff;display:flex;gap:14px;align-items:center">{ico('refresh',32,'#FFB547')}<div><b style="font:800 21px Inter">Updates & fixes</b><div style="font:500 17px Inter;color:#C5D2EE">We stay on after launch</div></div></div>'''
add(id="ig_1219_how_we_work", date="2026-12-19", fmt="Carousel (6)", keyword="Free consultation",
    slides=[
        doc("dark", f'''
<div class="abs" style="left:64px;top:230px;right:64px">
 <div style="font:800 30px Inter;color:#FFB547;letter-spacing:.06em">SWIPE →</div>
 <h1 style="font-size:122px;margin-top:22px">From idea<br>to launch<br>in {hl('4 steps','o')}</h1>
 <p class="b" style="margin-top:36px;max-width:760px">How we build your website, app or software, with no tech jargon.</p>
</div>
<div class="abs" style="left:64px;right:64px;top:1040px;display:flex;align-items:center;gap:0">
{''.join(f'<div style="width:86px;height:86px;border-radius:50%;background:{"#F08A1E" if i==0 else "rgba(255,255,255,.1)"};border:2px solid rgba(255,255,255,.25);display:flex;align-items:center;justify-content:center;font:800 32px Inter;color:#fff;flex:none">{i+1}</div>' + ('<div style="flex:1;height:3px;background:repeating-linear-gradient(90deg,rgba(255,255,255,.35) 0 14px,transparent 14px 24px)"></div>' if i<3 else '') for i in range(4))}
</div>''', page=1, total=6, tag="How we work"),
        step_slide(1, "Free consultation call", "Tell us about your business. We listen, ask questions and suggest what fits: a website, app, software or automation.", s1, 2),
        step_slide(2, "Plan & design", "We map the features and design the screens, so you can see your product before it is built.", s2, 3),
        step_slide(3, "Build & test", "Our engineers build it, test it along the way and keep you updated on progress.", s3, 4),
        step_slide(4, "Launch & support", "We launch with you and stay on for updates, fixes and improvements as you grow.", s4, 5),
        doc("orange", f'''
<div class="abs" style="left:64px;right:64px;top:240px">
 <h1 style="font-size:120px">Step 1 is<br>on us.</h1>
 <p class="b" style="margin-top:36px;color:#fff;font-size:40px;max-width:860px">Book a <b>free consultation call</b> and tell us what you want to build.</p>
</div>
<div class="abs" style="left:64px;top:840px;display:flex;flex-direction:column;gap:22px">{arrow_btn('Book via link in bio','nv')}<div style="font:700 30px Inter;color:#fff;margin-left:6px">or DM us “START”</div></div>
''', page=6, total=6, tag="Free consultation")],
    alt="Carousel: From idea to launch in 4 steps. 1 free consultation call, 2 plan and design, 3 build and test, 4 launch and support. Final slide: Step 1 is on us. Book a free consultation call.",
    caption="""How does an idea become a working website or app? Here's how we do it, in 4 simple steps 👇

1️⃣ Free consultation call: we understand your business and goals
2️⃣ Plan & design: you see the screens before we build
3️⃣ Build & test: our engineers build, test and keep you updated
4️⃣ Launch & support: we go live with you and stay on for updates

No confusing tech jargon and no surprises, just a clear process from start to finish.

Whether it's a website, mobile app, custom software or AI automation, Vgenerix works with businesses all over India.

📞 Step 1 is free. Tap the link in bio to book your consultation call, or DM us "START".

#AppDevelopment #WebDevelopment #SoftwareCompany #StartupIndia #SmallBusinessIndia #DigitalIndia #Vgenerix""")

# ------------------------------------------------------------------ IG 6: Dec 22 (Tue) AI chatbot missed calls, light
bot = f'''<div style="padding:56px 14px 14px;display:flex;flex-direction:column;gap:10px">
<div class="card" style="border-radius:16px;padding:12px 14px;display:flex;gap:10px;align-items:center;box-shadow:0 6px 16px rgba(0,0,0,.08)">{ico('phone',22,'#e5484d')}<div><b style="font:800 15px Inter;color:#0B1636">Missed call</b><div style="font:500 13px Inter;color:#8a96ad">+91 98xxx xxx21 · 9:42 PM</div></div></div>
<div style="font:700 12px Inter;color:#8a96ad;text-align:center;margin-top:4px">WhatsApp · auto-reply in seconds</div>
{bubble("Hi! Sorry we missed your call 🙏 I'm the clinic's assistant. Would you like to book an appointment?",True)}
{bubble("Yes, tomorrow evening",False)}
{bubble("Sure! Available: <b>6:00 PM</b> · <b>6:30 PM</b> · <b>7:15 PM</b>",True)}
{bubble("6:30 please",False)}
{bubble("Booked ✅ See you tomorrow at 6:30 PM.",True)}
</div>'''
add(id="ig_1222_ai_assistant", date="2026-12-22", fmt="Single image", keyword="BOT",
    slides=[doc("light", f'''
<div class="abs" style="left:56px;top:190px;transform:rotate(-3deg)">{phone(bot,420,860)}</div>
<div class="abs" style="left:530px;top:250px;width:500px">
 <h1 style="font-size:92px">Missed<br>a call?<br>{hl('Your AI')}<br>{hl('assistant')}<br>didn't.</h1>
</div>
<div class="abs" style="left:540px;top:800px;width:480px;display:flex;flex-direction:column;gap:16px">
 {''.join(f'<div class="card flex ac" style="gap:14px;padding:16px 20px;border-radius:20px;font:700 23px Inter;color:#0B1636">{ico(i,28,c)} {t}</div>' for i,t,c in [("clock","Replies 24×7","#1C60C4"),("calendar","Books appointments","#F08A1E"),("chat","Answers FAQs","#1C60C4")])}
</div>
<div class="abs" style="right:64px;bottom:118px">{arrow_btn('DM “BOT”')}</div>
''', tag="AI chatbot")],
    alt="A phone showing a missed call followed by an automatic WhatsApp assistant that books a 6:30 PM appointment. Headline: Missed a call? Your AI assistant didn't.",
    caption="""Missed a call? Your AI assistant didn't. 🤖📞

Every missed call or late reply could be a customer going to a competitor.

An AI WhatsApp assistant can:
⏰ Reply instantly, even at night or on holidays
📅 Show free slots and book appointments
❓ Answer common questions (timings, prices, location)
📋 Pass hot leads straight to you

Works well for clinics, salons, coaching classes, real estate, restaurants and service businesses.

Vgenerix builds AI chatbots and WhatsApp automation for businesses across India.

👉 DM "BOT" for a FREE consultation call
🌐 vgenerix.com (link in bio)

#AIChatbot #WhatsAppBot #AIAutomation #ClinicManagement #SmallBusinessIndia #CustomerService #Vgenerix""")

# ------------------------------------------------------------------ IG 7: Dec 24 (Thu) plan 2027, orange
cal = "".join(
    f'<div style="height:64px;border-radius:14px;display:flex;align-items:center;justify-content:center;font:700 24px Inter;{s}">{d}</div>'
    for d, s in [("", ""), ("", ""), ("", ""), ("", ""), ("1", "color:#0B1636;background:#F4F7FC"), ("2", "color:#8a96ad"), ("3", "color:#8a96ad")]
    + [(str(i), "color:#fff;background:#F08A1E;box-shadow:0 10px 20px rgba(240,138,30,.4)" if i == 6 else ("color:#8a96ad" if i % 7 in (2, 3) else "color:#0B1636;background:#F4F7FC")) for i in range(4, 22)]
)
add(id="ig_1224_plan_2027", date="2026-12-24", fmt="Single image", keyword="Free consultation",
    slides=[doc("orange", f'''
<div class="abs" style="left:64px;top:200px;right:64px">
 <h1 style="font-size:100px">Start 2027<br>with a plan,<br>not a {hl('wish list.','n','#FFFFFF')}</h1>
</div>
<div class="abs card" style="right:64px;top:600px;width:500px;padding:28px;transform:rotate(3deg)">
 <div class="flex ac jb"><b style="font:800 30px 'Inter Display';color:#0B1636">January 2027</b>{ico('calendar',32,'#F08A1E')}</div>
 <div style="display:grid;grid-template-columns:repeat(7,1fr);gap:8px;margin-top:18px;font:700 16px Inter;color:#8a96ad;text-align:center">{''.join(f'<div>{d}</div>' for d in "MTWTFSS")}</div>
 <div style="display:grid;grid-template-columns:repeat(7,1fr);gap:8px;margin-top:10px">{cal}</div>
</div>
<div class="abs" style="left:64px;top:610px;width:430px"><p class="b" style="color:#fff;font-size:34px">Website, app, software or AI automation: book a <b>free consultation</b> and start the new year with a clear plan.</p></div>
<div class="abs" style="left:56px;top:940px;transform:rotate(-3deg)">{notif('check','Consultation booked','Wed, 6 Jan · Free','#16a34a',400)}</div>
<div class="abs" style="left:64px;bottom:118px">{arrow_btn('Book via link in bio','nv')}</div>
''', tag="Plan 2027")],
    alt="A January 2027 calendar with a free consultation booked on 6 January. Headline: Start 2027 with a plan, not a wish list. Call to action: book via link in bio.",
    caption="""Start 2027 with a plan, not a wish list. ✨

"This year we'll finally get the website done."
"We need an app for our customers."
"Let's automate the follow-ups."

Sound like last year's list too? 😅

Use the holiday break to turn ideas into a clear plan:
🎯 What to build first
🧩 Website, app, software or automation: what fits
🗓️ A realistic timeline to get it done

Vgenerix is offering FREE consultation calls to businesses all over India so you can start the new year with clarity.

📅 Book your slot via the link in bio, or DM us "2027".

Merry Christmas from team Vgenerix 🎄

#NewYearGoals #BusinessGrowth #DigitalTransformation #SmallBusinessIndia #Entrepreneur #DigitalIndia #Vgenerix""")

# ------------------------------------------------------------------ IG 8: Dec 26 (Sat) 4 AI jobs carousel, blue
def ai_slide(n, title, body, illo, page):
    return doc("blue", f'''
<div class="abs" style="left:64px;top:200px;right:64px;display:flex;align-items:center;gap:22px">
 <div style="width:96px;height:96px;border-radius:28px;background:#F08A1E;display:flex;align-items:center;justify-content:center;font:800 44px 'Inter Display';color:#fff;flex:none">{n}</div>
 <h1 style="font-size:76px">{title}</h1>
</div>
<div class="abs" style="left:64px;right:64px;top:360px;height:600px">{illo}</div>
<div class="abs" style="left:64px;right:64px;top:1000px"><p class="b" style="color:#dbe6ff;font-size:36px">{body}</p></div>
''', page=page, total=6, tag="AI automation")


a1 = f'''<div class="abs glass" style="left:0;top:30px;width:470px;padding:24px;display:flex;flex-direction:column;gap:12px">{bubble("Can I book a demo class for my son?")}{bubble("Of course! Saturday 11 AM or Sunday 4 PM?",True)}{bubble("Sunday 4 PM")}{bubble("Done ✅ Reminder sent a day before.",True)}</div>
<div class="abs card" style="right:20px;top:200px;width:400px;padding:26px;transform:rotate(4deg)"><div class="flex ac" style="gap:12px;font:800 24px Inter;color:#0B1636">{ico('calendar',30,'#F08A1E')} Sunday</div>{''.join(f'<div style="margin-top:12px;padding:14px;border-radius:14px;font:700 19px Inter;{s}">{t}</div>' for t,s in [("2:00 PM · Booked","background:#eef2f9;color:#8a96ad"),("4:00 PM · Aarav (demo)","background:#1C60C4;color:#fff"),("5:00 PM · Open","background:#eef2f9;color:#0B1636")])}</div>'''
a2 = f'''<div class="abs glass" style="left:0;top:20px;width:560px;padding:26px;color:#fff"><div style="font:800 24px Inter;margin-bottom:16px">Top questions this week</div>{''.join(f'<div class="flex ac jb" style="padding:14px 0;border-top:1px solid rgba(255,255,255,.14);font:600 22px Inter;color:#dbe6ff"><span>{q}</span><span class="pill" style="background:#FFB54733;color:#FFB547;font-size:17px">Auto-answered</span></div>' for q in ["What are your timings?","Do you deliver?","What's the price?","Where are you located?"])}</div>
<div class="abs" style="right:10px;top:360px;transform:rotate(3deg)">{notif('clock','Replied at 1:12 AM','While you were asleep','#1C60C4',400)}</div>'''
a3 = f'''<div class="abs card" style="left:0;top:20px;width:520px;padding:26px"><div class="flex ac jb"><b style="font:800 24px Inter;color:#0B1636">New leads</b><span style="font:700 17px Inter;color:#8a96ad">from Instagram & website</span></div>
{''.join(f'<div class="flex ac jb" style="margin-top:14px;padding:12px 14px;border-radius:14px;background:#F4F7FC"><div class="flex ac" style="gap:12px">{avatar(a,c,40)}<span style="font:700 19px Inter;color:#0B1636">{n}</span></div><span class="pill" style="background:{sc}22;color:{sc};font-size:16px">{s}</span></div>' for a,c,n,s,sc in [("N","#F08A1E","Neha · 2BHK enquiry","Replied instantly","#16a34a"),("K","#1C60C4","Kiran · price list","Follow-up Day 2","#1C60C4"),("M","#0B1636","Manoj · site visit","Hot lead 🔥","#d97706")])}</div>
<div class="abs" style="right:0;top:330px;transform:rotate(-3deg)">{notif('bell','Hot lead for you','Manoj wants a site visit','#F08A1E',400)}</div>'''
a4 = f'''<div class="abs" style="left:40px;top:0;transform:rotate(-3deg)">{phone('<div style="background:#ECE5DD;height:100%;padding:60px 14px;display:flex;flex-direction:column;gap:10px">'+bubble("📊 <b>Daily summary · 9 PM</b><br>Sales: ₹48,200<br>Orders: 37<br>Top item: Kaju katli<br>Pending payments: 4",False,250)+'</div>',320,560)}</div>
<div class="abs card" style="right:0;top:110px;width:420px;padding:26px;transform:rotate(3deg)"><b style="font:800 22px Inter;color:#0B1636">This week</b><div style="margin-top:18px;height:180px;display:flex;align-items:flex-end;gap:14px">{''.join(f'<div style="flex:1;height:{h}%;border-radius:8px;background:{"#F08A1E" if i==6 else "#1C60C4"}"></div>' for i,h in enumerate([45,60,52,70,64,80,95]))}</div><div class="flex jb" style="margin-top:10px;font:600 15px Inter;color:#8a96ad">{''.join(f'<span>{d}</span>' for d in "MTWTFSS")}</div></div>'''
add(id="ig_1226_ai_jobs", date="2026-12-26", fmt="Carousel (6)", keyword="AI",
    slides=[
        doc("blue", f'''
<div class="abs" style="left:64px;right:64px;top:250px">
 <div style="font:800 30px Inter;color:#FFB547;letter-spacing:.06em">SWIPE →</div>
 <h1 style="font-size:124px;margin-top:22px">4 jobs AI<br>can do for your<br>{hl('business','w')}</h1>
 <p class="b" style="margin-top:40px;color:#dbe6ff;max-width:820px">Not robots. Just less repetitive work for you and your team.</p>
</div>
<div class="abs" style="left:64px;right:64px;top:1020px;display:flex;gap:14px;flex-wrap:wrap">{''.join(f'<span class="pill" style="background:rgba(255,255,255,.14);color:#fff;font-size:24px;padding:14px 22px">{t}</span>' for t in ["Bookings","FAQs","Lead follow-up","Daily reports"])}</div>
''', page=1, total=6, tag="AI automation"),
        ai_slide(1, "Take bookings", "Customers pick a slot on WhatsApp or your website. Reminders go out automatically.", a1, 2),
        ai_slide(2, "Answer FAQs 24×7", "Timings, prices, delivery, location: answered instantly, day or night.", a2, 3),
        ai_slide(3, "Follow up every lead", "Every enquiry gets a quick reply and timely follow-ups, so none slip through the cracks.", a3, 4),
        ai_slide(4, "Send daily reports", "Sales, orders and pending payments land on your WhatsApp every evening.", a4, 5),
        doc("orange", f'''
<div class="abs" style="left:64px;right:64px;top:240px">
 <h1 style="font-size:112px">Which job<br>would you hand<br>to AI first?</h1>
 <p class="b" style="margin-top:36px;color:#fff;font-size:38px;max-width:880px">Tell us in the comments, or get a <b>free consultation call</b> to find out what you can automate.</p>
</div>
<div class="abs" style="left:64px;top:930px">{arrow_btn('DM us “AI”','nv')}</div>
''', page=6, total=6, tag="Free consultation")],
    alt="Carousel: 4 jobs AI can do for your business: take bookings, answer FAQs 24x7, follow up every lead, send daily reports. Final slide: DM AI for a free consultation call.",
    caption="""4 jobs AI can do for your business, starting this week 👇

1️⃣ Take bookings: customers choose a slot and get reminders automatically
2️⃣ Answer FAQs 24×7: timings, prices and location, answered instantly
3️⃣ Follow up every lead: no enquiry is forgotten
4️⃣ Send daily reports: sales and pending payments on WhatsApp every evening

AI automation isn't only for big companies. It's for any business that's tired of doing the same tasks every day.

💬 Which one would you automate first? Tell us in the comments!

👉 DM "AI" for a FREE consultation call. Vgenerix builds AI and WhatsApp automation for businesses across India.

#AIAutomation #ArtificialIntelligence #WhatsAppAutomation #SmallBusinessIndia #BusinessGrowth #MSME #Vgenerix""")

# ------------------------------------------------------------------ IG 9: Dec 29 (Tue) services hub, dark
nodes = [("monitor", "Websites", 0), ("smartphone", "Mobile apps", 60), ("code", "Custom software", 120), ("cpu", "AI automation", 180), ("pen", "UI/UX design", 240), ("cloud", "SaaS products", 300)]
import math
orbit = ""
for icn, label, ang in nodes:
    a = math.radians(ang - 90)
    x, y = 470 + 360 * math.cos(a), 400 + 300 * math.sin(a)
    orbit += f'<div class="abs glass" style="left:{x-130:.0f}px;top:{y-44:.0f}px;width:260px;padding:16px 18px;display:flex;gap:12px;align-items:center;color:#fff;font:800 22px Inter;border-radius:22px">{ico(icn,30,"#FFB547")}{label}</div>'
add(id="ig_1229_services", date="2026-12-29", fmt="Single image", keyword="Free consultation",
    slides=[doc("dark", f'''
<div class="abs" style="left:70px;top:190px;width:940px;height:800px">
 <svg class="abs" style="left:0;top:0" width="940" height="800"><ellipse cx="470" cy="400" rx="360" ry="300" fill="none" stroke="rgba(255,255,255,.22)" stroke-width="2" stroke-dasharray="8 10"/><ellipse cx="470" cy="400" rx="230" ry="190" fill="none" stroke="rgba(240,138,30,.35)" stroke-width="2"/></svg>
 <div class="abs" style="left:300px;top:300px;width:340px;height:200px;border-radius:40px;background:#fff;display:flex;align-items:center;justify-content:center;box-shadow:0 0 0 18px rgba(255,255,255,.06),0 30px 80px rgba(0,0,0,.4)"><img src="{LOGO}" style="width:270px"></div>
 {orbit}
</div>
<div class="abs" style="left:64px;right:64px;top:1000px">
 <h1 style="font-size:92px">One team for<br>{hl('everything digital.','o')}</h1>
</div>
<div class="abs" style="right:64px;top:200px"></div>
''', tag="Our services")],
    alt="Vgenerix logo at the centre of an orbit of six services: websites, mobile apps, custom software, AI automation, UI/UX design and SaaS products. Headline: One team for everything digital.",
    caption="""One team for everything digital. 💡

Stop juggling a website guy, an app freelancer and an automation vendor. Vgenerix brings it together:

🌐 Websites: fast, mobile-friendly, built to bring enquiries
📱 Mobile apps: Android, iOS and cross-platform
🧩 Custom software: billing, inventory, CRM, portals
🤖 AI automation: WhatsApp bots, reminders, follow-ups
🎨 UI/UX design: products people enjoy using
☁️ SaaS products: for founders building something new

One partner, one point of contact, and support after launch.

We work with businesses all over India, from small shops to growing manufacturers.

📞 Book a FREE consultation call via the link in bio, or DM us "HELLO".

#SoftwareDevelopment #WebDevelopment #MobileAppDevelopment #AIAutomation #ITCompanyIndia #SmallBusinessIndia #Vgenerix""")

# ------------------------------------------------------------------ IG 10: Dec 31 (Thu) Hello 2027, light
conf = "".join(
    f'<div class="abs" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-radius:{r}px;background:{c};transform:rotate({rot}deg)"></div>'
    for x, y, w, h, r, c, rot in [(120, 230, 26, 12, 4, "#F08A1E", 20), (900, 260, 22, 22, 11, "#3B82F6", 0), (820, 420, 30, 12, 4, "#FFB547", -30), (180, 520, 18, 18, 9, "#1C60C4", 0), (960, 600, 28, 10, 4, "#F08A1E", 45), (90, 700, 24, 10, 4, "#3B82F6", -15), (600, 200, 16, 16, 8, "#F08A1E", 0), (700, 640, 20, 20, 4, "#1C60C4", 30)]
)
add(id="ig_1231_hello_2027", date="2026-12-31", fmt="Single image", keyword="2027",
    slides=[doc("light", f'''{conf}
<div class="abs" style="left:0;right:0;top:250px;text-align:center">
 <div style="font:800 36px Inter;color:#F08A1E;letter-spacing:.2em">HELLO</div>
 <div style="font:800 330px/1 'Inter Display';letter-spacing:-.07em;background:linear-gradient(100deg,#0B1636 10%,#1C60C4 50%,#F08A1E 90%);-webkit-background-clip:text;color:transparent;margin-top:6px">2027</div>
</div>
<div class="abs" style="left:64px;right:64px;top:720px;text-align:center">
 <h1 style="font-size:84px">Let's build what's next<br>for {hl('your business.')}</h1>
 <p class="b" style="margin-top:34px">Thank you for being with us in 2026. Happy New Year from team Vgenerix!</p>
</div>
<div class="abs" style="left:0;right:0;bottom:120px;display:flex;justify-content:center">{arrow_btn('DM “2027” for a free consultation')}</div>
''', tag="Happy New Year")],
    alt="Festive confetti around a large gradient '2027'. Headline: Let's build what's next for your business. Happy New Year from team Vgenerix. Call to action: DM 2027 for a free consultation.",
    caption="""Hello 2027! 🎉

Thank you for following, sharing and talking with us this year.

If 2027 is the year you finally:
🌐 Launch that website
📱 Build your own app
🧩 Replace registers with software
🤖 Automate the repetitive work

…we'd love to help you build it.

👉 DM us "2027" for a FREE consultation call and let's plan your first digital win of the year.

Happy New Year from all of us at Vgenerix! 🥳

#HappyNewYear2027 #NewYearNewGoals #DigitalIndia #SmallBusinessIndia #Entrepreneur #BusinessGrowth #Vgenerix""")
