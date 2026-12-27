# Object Sheet

One object per lecture, 25 in all, for openings, section breaks, and discussion slides.
These replace most uses of the character cast. Characters are kept for real conversations.

## How to make it

1. Paste the prompt below into the image generator. Ask for a **square** image at the
   **largest size** it offers (4096 px if possible, at least 2048 px).
2. Check the result against the list under the prompt.
3. Save it as `images/objects/sheet-1.png` (PNG, not JPG) and push it, or attach it in chat.

## The prompt

```text
Create one square image: a sprite sheet of 25 separate objects in a strict 5 x 5 grid
(5 rows, 5 columns, equal square cells). One subject per cell, centered, filling about
70% of its cell, with wide empty space on every side. Nothing touches or crosses into
another cell. Do not draw grid lines, borders, frames, or numbers.

BACKGROUND: one perfectly flat, solid magenta (#FF00FF) across the whole image. No
gradient, texture, floor, cast shadows, glow, or reflections on the background.

STYLE: muted editorial illustration for a serious college textbook. Matte gouache look
with subtle paper grain inside the objects, clean crisp edges, no black cartoon outline,
simple realistic proportions, soft light from the upper left. Same three-quarter view,
level of detail, and lighting for all 25. Calm and dignified, not cute, not cartoonish,
not glossy 3D.

COLORS: deep teal, dark slate, warm amber, cream, and soft gray, with small touches of
brick red. Never use pink, purple, or magenta in an object. Draw glass and clear plastic
as opaque pale blue-gray, so the background does not show through.

NO TEXT: no letters, numbers, logos, symbols, or fake writing. Every label, card, form,
screen, and sign is blank. No people, faces, or hands.

THE 25 OBJECTS, left to right, top to bottom:

Row 1
1. A 1960s kidney dialysis machine: a round steel tank on a wheeled stand, coiled tubing
2. An open brown leather wallet with one blank cream card sliding out
3. Three round magnifying lenses with handles, fanned out: one teal, one amber, one gray
4. A worn, old-fashioned leather doctor's bag, closed
5. A clipboard holding a blank form, with a pen resting across it

Row 2
6. Two identical pill bottles side by side, both with blank labels
7. A small rack of sealed blood sample tubes, with one tube lying in front of it
8. A violin with a hospital IV line running from it to an IV bag on a short stand
9. A wooden judge's gavel with a stethoscope looped around it
10. A motorcycle helmet with the visor down

Row 3
11. An empty hospital bassinet with a blank price tag hanging from its rail
12. An open mail-in DNA test box with a saliva collection tube inside
13. A DNA double helix model with one rung being lifted out by metal tweezers
14. A hospital ventilator on wheels with a blank screen and a coiled breathing tube
15. An empty wooden armchair beside a small round table holding one glass of water

Row 4
16. A medical organ transport cooler, closed, with a carrying handle
17. A very long paper bill, blank, curling down and folding over itself
18. An old cast-iron hand water pump with a long handle
19. A smartphone with a blank screen, leaning beside a small vaccine vial
20. A chest X-ray film clipped to a glowing light box

Row 5
21. A plain, sealed matte black cube with a stethoscope plugged into its side
22. A wooden trail signpost with three blank arrow boards pointing different ways
23. An empty manual wheelchair facing the bottom of three stone steps
24. A clear-sided laboratory cage with one small white mouse inside
25. A blank yellow livestock ear tag looped through a blank white hospital wristband
```

## Check before saving

- There are 25 objects in the order listed, with none missing, repeated, or merged.
- Every object sits inside its own cell, with magenta all the way around it.
- The magenta is flat, with no shadows under the objects.
- There is no writing, even scribbles, on the card, form, labels, bill, or screens.

If one or two objects are wrong, keep the sheet and send this in the same chat:

```text
Keep the image exactly as it is. Change only row [R], column [C]: [paste that object's
line again]. Same style, same flat #FF00FF background, no text, nothing crossing into
another cell.
```

If the objects run together, ask for the sheet again as two images: rows 1-3 (a 5 x 3
grid), then rows 4-5 (a 5 x 2 grid). Save them as `sheet-1a.png` and `sheet-1b.png`.

## Which lecture each object is for

| | Col 1 | Col 2 | Col 3 | Col 4 | Col 5 |
|---|---|---|---|---|---|
| **Row 1** | Week 0 | 1A | 1B | 2A | 2B |
| **Row 2** | 3A | 3B | 4A | 4B | 5A |
| **Row 3** | 5B | 6A | 6B | 7A | 7B |
| **Row 4** | 8A | 8B | 9A | 9B | 10A |
| **Row 5** | 10B | 11A | 11B | 12A | 12B |

## Status

The sheet was made and cut up in December 2026 with `split_objects.py`, which names each
cut-out for its subject (`wallet-card.png`, `violin-iv.png`, and so on). The sheet itself is
kept local. Each cut-out is about 300 px wide, so show it at 300-350 px on a slide, not larger.
