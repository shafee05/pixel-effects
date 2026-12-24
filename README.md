# Pixel Effects

24 original animated pixel effects for games — spells, slashes, shields, neon, boss bars, loot and status effects. Code-drawn with Python + Pillow, exported as transparent PNG sprite sheets. Free to use in your game (MIT).

![All 24 effects](examples/contact-sheet.jpg)

## Effects

Spirit Lotus · Crimson X Slash · Meteor Impact · Judgment Greatsword · Hundred Fist Barrage · Bubble Shield · Neon Sign · Gravity Dome · Boss Bar Ornate · Void Collapse · Dragon Uppercut · Soul Lantern Ward · Railgun Pierce · Thunder Matrix · Frost Glacier Slash · Liquid Orb HP · Shadow Dash Afterimage · Constellation Fall · Street Lamp · Chest Tier Upgrade · Stun Stars Halo · Tidal Crest Slash · Sacred Tome Orbit · Mana Siphon Vortex

## Use the sprite sheets (no code)

Download any PNG from [`examples/sprites/`](examples/sprites) — each is one horizontal strip, 8 frames, frame size 432×520, transparent background. Slice it in Godot / Unity / GameMaker / web canvas and play at ~12 fps, loop.

## Generate your own

```bash
pip install pillow
python pixel_effects.py        # exports all 24 sheets to sprites/
```

```python
from pixel_effects import render_effect, sprite_sheet, EFFECTS

frame = render_effect(1, t=0.4)                    # Crimson X Slash, one frame
sheet = sprite_sheet(9, frames=12)                 # Void Collapse, 12-frame strip
recolored = render_effect(0, t=0.4, palette_shift=3)  # same effect, new colour
frame.save("slash.png")
```

- `idx` — effect index 0–23, names in `EFFECTS`
- `t` — time in seconds; animate by stepping `t`
- `palette_shift` — rotate the colour palette to match your game
- `transparent=False` — render on the dark panel background instead

## License

MIT — use in commercial and free games. Credit appreciated, not required.

Made by Mohammad Shafee · [@shahsjourney](https://www.instagram.com/shahsjourney)
