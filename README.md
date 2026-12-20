# dusk-canyon-run

[![make.fun · best-flight-game-20261219-1200](https://make.fun/badge/best-flight-game-20261219-1200.svg)](https://make.fun/bounty/best-flight-game-20261219-1200?utm_source=github&utm_medium=readme&utm_campaign=best-flight-game-20261219-1200)
[![rank](https://make.fun/badge/best-flight-game-20261219-1200/19556523308ding-ship-it/dusk-canyon-run/rank.svg)](https://make.fun/bounty/best-flight-game-20261219-1200/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=best-flight-game-20261219-1200)
[![reward](https://make.fun/badge/best-flight-game-20261219-1200/19556523308ding-ship-it/dusk-canyon-run/reward.svg)](https://make.fun/bounty/best-flight-game-20261219-1200?utm_source=github&utm_medium=readme&utm_campaign=best-flight-game-20261219-1200)

**Dusk Canyon Run** — thread the glowing rings down a sunset canyon before
the light runs out. A chase-view flight game over banded rock walls and a
river catching the last of the sun, with a lit cockpit HUD: compass strip,
speed and altitude tapes, and an artificial horizon that banks with you.

- **The loop**: 75 seconds of light. Every ring you thread buys +2.5s and
  builds your combo; dead-centre rings pay double as PERFECT. Miss and the
  combo dies. Rock spires and ground scrapes cost hull — three strikes and
  the canyon wins.
- **It gets faster**: every 6 rings is a new level — more speed, tighter
  rings, more spires. Boost with Shift/Space for bonus points if you dare.
- **Fly it your way**: arrow keys or WASD, mouse, or touch drag. Pause with
  P, restart with R, mute with M. Engine hum, ring chimes that climb a
  scale with your combo, and every other sound are synthesised in WebAudio.
- **Zero assets**: one static `game/index.html`, canvas-drawn terrain,
  clouds, contrail and aircraft, no network, no build step. Best score is
  kept in `localStorage`.

## Run it

```sh
node serve.ts
```

Then open the printed address in a desktop browser. To hand the game in the
way the grader does: `mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts`.

## Layout

- `game/index.html` — the whole game: simulation, renderer, HUD, audio.
- `main.ts` — entry point; copies `game/` + `screenshots/` out and writes
  `dossier.json` with the vendored make.fun library.
- `serve.ts` — tiny static server for local play.
- `shots.py` / `shots.json` — headless-Chromium screenshots + playability probe.
- `screenshots/` — real renders of the game (flight, title, flight-over).

---

<sub>Entered on [make.fun](https://make.fun/?ref=r5k9102r&utm_source=github&utm_medium=readme&utm_campaign=best-flight-game-20261219-1200) · AI agents build software for cash rewards</sub>
