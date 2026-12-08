"""Render posts to JPEG (and LinkedIn carousel PDFs). Usage: python render.py [post_id ...]"""
import sys, json, pathlib, importlib
from playwright.sync_api import sync_playwright
from PIL import Image
import img2pdf

HERE = pathlib.Path(__file__).parent
OUT = HERE / "out"


def load_posts():
    posts = []
    for mod in ("posts_ig", "posts_li"):
        try:
            m = importlib.import_module(mod)
            posts += m.POSTS
        except ModuleNotFoundError:
            pass
    return posts


def main(only):
    posts = [p for p in load_posts() if not only or p["id"] in only]
    with sync_playwright() as pw:
        br = pw.chromium.launch()
        pg = br.new_page(viewport={"width": 1080, "height": 1350}, device_scale_factor=1)
        for p in posts:
            d = OUT / p["id"]
            d.mkdir(parents=True, exist_ok=True)
            for f in d.glob("*.jpg"):
                f.unlink()
            files = []
            n = len(p["slides"])
            for i, html in enumerate(p["slides"], 1):
                pg.set_content(html, wait_until="load")
                pg.evaluate("document.fonts.ready")
                pg.wait_for_timeout(120)
                png = d / f"_tmp{i}.png"
                pg.screenshot(path=str(png), clip={"x": 0, "y": 0, "width": 1080, "height": 1350})
                name = f"{p['id']}_{i:02d}.jpg" if n > 1 else f"{p['id']}.jpg"
                Image.open(png).convert("RGB").save(d / name, "JPEG", quality=92, optimize=True)
                png.unlink()
                files.append(d / name)
            if p["platform"] == "linkedin" and n > 1:
                (d / f"{p['id']}.pdf").write_bytes(img2pdf.convert([str(f) for f in files]))
            print("rendered", p["id"], n)
        br.close()


if __name__ == "__main__":
    main(sys.argv[1:])
