# Gourmet Bar

A hand-drawn, story-driven 2D game built with Python and the [Arcade](https://api.arcade.academy/) library. The player follows Sam through a day that ends at the Gourmet Bar café — walking through rooms, talking to characters, playing an iPad mini-game and finishing with an interactive dinner scene.

Group assignment for the **Imaging and Special Effects (IASE)** module, Asia Pacific University — Group 7.

![Main menu](docs/screenshot-menu.png)

## Features

- **Multiple scenes** (`Scene1a` → `Scene4`) with a shared `BaseView`, fade transitions and dialogue boxes
- **Fake-3D walking room** — WASD movement with perspective projection (far objects shrink toward the horizon)
- **iPad mini-game "Cup Dodge"** — the iPad zooms in from the table, the game runs on its screen, then it powers off and returns
- **Interactive dinner** — drag cutlery to pick up food, eat and drink with sound effects
- **Particle effects** — e.g. rising steam from hot food, in `Particles/`
- **Sound manager** for music and effects, plus a settings menu

## Tech

Python 3.12 · Arcade 3.3 · Pillow

## Run it

```bash
pip install -r requirements.txt
python main.py
```

## My contributions

I worked mainly on **Scene 2**: the walkable café/room scene, the iPad zoom animation (`Objects/Ipad.py`), the **Cup Dodge** mini-game (`Objects/Scene2/CupDodge.py`) and the menu book (`Objects/Scene2/MenuBook.py`).

## Team

| Member | GitHub |
|---|---|
| Yap Hao Yu | [@Yuyu9487](https://github.com/Yuyu9487) |
| Guan Wui Xuan | [@GUANWUIXUAN](https://github.com/GUANWUIXUAN) |
| Kaw Wen Xuan | Ayatsuki |
| Me | [@Coolman18181818](https://github.com/Coolman18181818) |

The full commit history from the original team repository is preserved.
