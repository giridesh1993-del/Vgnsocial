import json, shutil, pathlib, datetime, zipfile
from PIL import Image, ImageDraw, ImageFont
import posts_ig, posts_li

HERE = pathlib.Path(__file__).parent
OUT = HERE / "out"
PKG = HERE / "Vgenerix_December_2026_Social_Posts"
if PKG.exists():
    shutil.rmtree(PKG)
PKG.mkdir()

posts = sorted(posts_ig.POSTS + posts_li.POSTS, key=lambda p: (p["date"], p["time"]))
rows = []
for p in posts:
    lim = 2200 if p["platform"] == "instagram" else 3000
    assert len(p["caption"]) <= lim, (p["id"], len(p["caption"]))
    day = datetime.date.fromisoformat(p["date"])
    folder = PKG / f"{p['date']}_{p['platform']}_{p['id'].split('_',2)[2]}"
    folder.mkdir()
    for f in sorted((OUT / p["id"]).iterdir()):
        shutil.copy(f, folder / f.name)
    when = f"{day.strftime('%a %d %b %Y')}, {'7:30 PM' if p['platform']=='instagram' else '2:30 PM'} IST"
    (folder / "caption.txt").write_text(
        f"PLATFORM: {p['platform'].title()}\nPOST TIME: {when}\nFORMAT: {p['fmt']}\n"
        + (f"LEAD KEYWORD: {p['keyword']}\n" if p.get("keyword") else "")
        + f"\n--- CAPTION (copy from here) ---\n{p['caption']}\n\n--- ALT TEXT ---\n{p['alt']}\n", encoding="utf-8")
    rows.append((p, when, folder.name))

# README schedule
lines = ["# Vgenerix social posts, 9–31 December 2026", "",
         "Instagram (India-wide local leads): 7:30 PM IST, Tue/Thu/Sat.",
         "LinkedIn (overseas B2B leads): 2:30 PM IST = 9:00 AM UK, 10:00 AM CET, 1:00 PM UAE. Mon/Wed/Fri.", "",
         "| Date | Time (IST) | Platform | Format | Post | Lead CTA |", "|---|---|---|---|---|---|"]
for p, when, fn in rows:
    cta = f'DM "{p["keyword"]}" + free consultation' if p.get("keyword") and p["keyword"] not in ("Free consultation",) else "Free consultation call"
    lines.append(f"| {when.split(',')[0]} | {when.split(', ')[1].replace(' IST','')} | {p['platform'].title()} | {p['fmt']} | {fn} | {cta} |")
lines += ["", "## Lead handling", "",
          "- Instagram DM keywords: WEB (website), APP (mobile app), AUTO (payment automation), SOFT (custom software), START / HELLO (any project), BOT (AI chatbot), AI (AI automation), 2027 (new-year consult).",
          "- Reply to every keyword DM within a few hours: thank them, ask 2 questions (business type, what they want to build), and share a booking link or phone number for the free consultation call.",
          "- LinkedIn: all posts send people to https://www.vgenerix.com/ to book a free consultation call. Reply to every comment and follow up commenters by DM.",
          "- Put a booking link (e.g. Calendly or a vgenerix.com contact page) in the Instagram bio before 10 Dec: several posts say 'link in bio'.",
          "", "## Files", "", "- One folder per post: images (JPEG, 1080×1350), caption.txt with caption, hashtags and alt text.",
          "- LinkedIn carousels also include a PDF to upload as a document post.",
          "- _preview: contact sheets. _source: the code that generated the designs.", ""]
(PKG / "README.md").write_text("\n".join(lines), encoding="utf-8")

# preview sheets
prev = PKG / "_preview"
prev.mkdir()
try:
    font = ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-Bold.otf", 20)
except Exception:
    font = ImageFont.load_default()
for plat in ("instagram", "linkedin"):
    ps = [r for r in rows if r[0]["platform"] == plat]
    W, H = 270, 338
    sheet = Image.new("RGB", (40 + 6 * (W + 12), 20 + len(ps) * (H + 46)), "white")
    d = ImageDraw.Draw(sheet)
    for ri, (p, when, fn) in enumerate(ps):
        y = 20 + ri * (H + 46)
        d.text((20, y), f"{when}  ·  {p['fmt']}", fill="#0B1636", font=font)
        imgs = sorted((OUT / p["id"]).glob("*.jpg"))
        for ci, f in enumerate(imgs[:6]):
            sheet.paste(Image.open(f).resize((W, H)), (20 + ci * (W + 12), y + 32))
    sheet.save(prev / f"{plat}_preview.jpg", quality=82)

src = PKG / "_source"
src.mkdir()
for f in ("vg.py", "posts_ig.py", "posts_li.py", "render.py", "package.py", "logo_rgba.png"):
    shutil.copy(HERE / f, src / f)
shutil.copy(HERE / "logo_rgba.png", PKG / "Vgenerix_logo.png")

# machine-readable schedule (used by the posting tasks)
json.dump([{"id": p["id"], "platform": p["platform"], "date": p["date"], "time_ist": "19:30" if p["platform"] == "instagram" else "14:30",
            "format": p["fmt"], "folder": fn, "images": [f.name for f in sorted((OUT / p["id"]).glob("*.jpg"))],
            "caption": p["caption"], "alt": p["alt"]} for p, when, fn in rows],
          open(PKG / "schedule.json", "w"), ensure_ascii=False, indent=1)

zp = HERE / "Vgenerix_December_2026_Social_Posts.zip"
with zipfile.ZipFile(zp, "w", zipfile.ZIP_DEFLATED) as z:
    for f in PKG.rglob("*"):
        z.write(f, f.relative_to(HERE))
print(len(rows), "posts;", zp.stat().st_size // 1024, "KB")
print("\n".join(lines[5:26]))
