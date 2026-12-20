"""Take the entry screenshots from the real game in headless Chromium,
then probe playability: steering, ring scoring, rock damage, pause, restart.

Serves game/ on a local port, opens each ?shot= staging state at 1280x800,
and saves JPEGs under screenshots/ (each must stay under 256 KiB).
Run with the workspace venv python (it has playwright).
"""
import functools
import http.server
import json
import pathlib
import threading

from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).parent
SHOTS = json.loads((ROOT / "shots.json").read_text())


def main() -> None:
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(ROOT / "game"))
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    port = server.server_address[1]
    threading.Thread(target=server.serve_forever, daemon=True).start()
    errors = []
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        page = browser.new_page(viewport={"width": 1280, "height": 800})
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
        for shot in SHOTS:
            page.goto(f"http://127.0.0.1:{port}/index.html{shot['query']}")
            page.wait_for_timeout(1100)
            page.screenshot(path=str(ROOT / "screenshots" / shot["name"]), type="jpeg", quality=82)
            print("shot", shot["name"])

        # Playability probe on a fresh run.
        page.goto(f"http://127.0.0.1:{port}/index.html?seed=11")
        page.wait_for_timeout(500)
        page.click("#btn-start")
        page.wait_for_timeout(400)
        st = page.evaluate("window.__dusk.state()")
        assert st["mode"] == "play", st
        x0 = st["px"]
        page.keyboard.down("ArrowRight")
        page.wait_for_timeout(650)
        page.keyboard.up("ArrowRight")
        st = page.evaluate("window.__dusk.state()")
        assert st["px"] > x0 + 0.15, f"steering right did not move plane: {x0} -> {st['px']}"
        print("steer ok, px", round(x0, 2), "->", round(st["px"], 2))

        # Ring on the nose must score.
        before = page.evaluate("window.__dusk.state()")
        page.evaluate("window.__dusk.ringOnNose()")
        page.wait_for_timeout(500)
        st = page.evaluate("window.__dusk.state()")
        assert st["rings"] == before["rings"] + 1 and st["score"] > before["score"], (before, st)
        print("ring scoring ok, score", before["score"], "->", st["score"])

        # Rock on the nose must cost hull.
        page.evaluate("window.__dusk.rockOnNose()")
        page.wait_for_timeout(500)
        st2 = page.evaluate("window.__dusk.state()")
        assert st2["hull"] == st["hull"] - 1, (st, st2)
        print("rock damage ok, hull", st["hull"], "->", st2["hull"])

        # Pause / resume / restart.
        page.keyboard.press("p")
        page.wait_for_timeout(200)
        assert page.evaluate("window.__dusk.state().mode") == "pause"
        page.click("#btn-resume")
        page.wait_for_timeout(200)
        assert page.evaluate("window.__dusk.state().mode") == "play"
        page.keyboard.press("r")
        page.wait_for_timeout(300)
        st3 = page.evaluate("window.__dusk.state()")
        assert st3["mode"] == "play" and st3["score"] == 0 and st3["hull"] == 3, st3
        print("pause/resume/restart ok")
        browser.close()
    server.shutdown()
    if errors:
        raise SystemExit(f"page errors: {errors}")
    for shot in SHOTS:
        size = (ROOT / "screenshots" / shot["name"]).stat().st_size
        print(shot["name"], size, "bytes")
        assert size <= 262144, f"{shot['name']} over 256 KiB"


if __name__ == "__main__":
    main()
