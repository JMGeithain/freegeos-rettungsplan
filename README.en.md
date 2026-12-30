# Escape Plan for FreeGEOS

> **Version 1.1.3** (30 December 2026): GitHub comments for the planner engine merged into 1.1.2 (comments only, no code); About box reads “Programmed with the help of AI (Muse, ChatGPT and Claude)”. Confirmed by Johannes (“super, everything works”) and uploaded.

[Deutsch](README.md)

Draw escape and evacuation plans according to ISO 23601 under FreeGEOS
(PC/GEOS). Escape Plan is the English edition of *Rettungsplan*. It contains the
tools, menus and tool bars of GeoDraw plus the **Plan** menu and the **Plan** bar.

![Program window](bilder/programm-en.png)

> **Important:** The program helps with drawing and checks formal requirements.
> Before a plan is displayed, a competent person must check on site that escape
> routes, signs and emergency numbers are correct. National rules may differ from
> ISO 23601.

## Installation

Copy `ESCPL.GEO` from the folder `fertig` to the folder `WORLD` of your FreeGEOS
installation, and `EXAMPLE_.000` (the *Example Plan*) to the folder `DOCUMENT`.
`ESCPLEC.GEO` is the error-checking version for the EC system.

The English and the German edition can be installed side by side and open each
other's plans. Texts already on a plan keep their language; *Set up plan* and
*Update legend* write them again in the language of the program.

## Seven steps to a plan

1. **Set up plan**: sheet (A3, for single rooms A4), title and plan details.
2. **Room**, **Wall**, **Door**, **Window**: draw the floor plan. Outer walls
   from 17.5 cm, inner walls thinner.
3. **Escape area**: click in a corridor or stairwell, it turns green.
4. **Escape route**: drag in the direction of escape; arrows are added.
5. **Choose signs**: place emergency exits, first aid, fire extinguishers, then
   the blue **You are here** mark.
6. *Plan → Update legend*: the legend shows exactly what is on the plan.
7. *Plan → Check plan*, then print.

## Plan menu and Plan bar

| Command | Effect |
|---|---|
| Set up plan | title bar, fire action, accident action, legend, overview plan, plan details |
| Wall, Room, Door, Window, Dimension | floor plan in real dimensions; also *Room* and *Wall by dimensions* |
| Room name | name from the list, with floor area if wanted |
| Escape area | fill an enclosed room in light green (corridor) or green (stairwell) |
| Escape route | green band with direction arrows, width selectable |
| Signs and building elements | 32 signs to ISO 7010, direction arrows, stairs, lift, furniture |
| You are here | blue dot; there is always only one |
| Update legend | rebuild the legend |
| Check plan | report with OK / MISSING / Note |
| Rotate plan | in steps of 90 degrees; signs and texts stay upright |
| Centre plan / Select plan without frame | align the drawing or edit it as a whole |
| Scale | 1:20 to 1:350, converts the drawing if wanted |

## Good to know

- Draw in the final scale. After converting to a smaller scale walls may be too
  thin; the check reports this.
- After rotating, check the direction of the emergency exit signs (left/right).
- Rotating, centring, setting up and converting cannot be undone with *Undo*.
- To print on A3, choose the paper size "A3" under *Options* in the print dialog.
- The instructions are text objects and can be changed with the text tool.
- The emergency number is preset to 112; change it in *Set up plan*.
- Dimensions are metric, dates are suggested as year-month-day.

The rules implemented here are based on the public preview of ISO 23601:2020 and
on publications about it, not on the full text of the standard.

## Building

The English source is generated from the German one; all texts are in
`englisch/texte.txt`:

```
python3 tools/make_englisch.py
cp -r EscapePlan $LOCAL_ROOT/Appl/EscapePlan
cd $LOCAL_ROOT/Appl/EscapePlan
mkmf && pmake depend
pmake escpl.geo escplec.geo
```

---

2026 © Johannes Möller, Syhra · Apache-2.0 · Signs: `@iso-safety-signs/assets` (MIT)
