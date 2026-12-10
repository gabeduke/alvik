# Handheld grip for the Wio Terminal remote

A gamepad-shaped holder for the [Wio Terminal remote](../../remotes/wio_remote/), with a battery box
on the back so the remote needs no USB cable. Units are millimetres.

![The grip with a stand-in Wio in it](grip_front.jpg)

**Not printed yet.** The shapes are closed solids, checked in Blender. Whether the Wio fits, whether
the catch clicks, and how the battery lasts are still guesses. Print `fit_test.stl` first.

| File | What it is for | Size | Prints |
|---|---|---|---|
| `fit_test.stl` | Just the pocket, the lips and the catch, with an open back: a fifth of the plastic | 86 x 66 x 16.6 | back down |
| `wio_grip.stl` | The grip: the Wio slides in from the top, handles either side, room for the USB-C plug below | 128 x 114 x 16.6 | back down |
| `battery_box.stl` | Screws onto the grip's back and holds the battery pack | 90 x 54 x 20 | floor down |

They are built by `../build_wio_grip.py`, not edited by hand:

```sh
/Applications/Blender.app/Contents/MacOS/Blender -b --python models/build_wio_grip.py
/Applications/Blender.app/Contents/MacOS/Blender -b --python models/build_wio_grip.py -- --preview /tmp/grip   # also PNGs
```

## How it goes together

1. **The wires first.** Push the pigtail's two wires from the front through the slot at the bottom
   of the plug chamber, so they come out at the back.
2. **The plug, then the Wio.** Plug the pigtail into the Wio's bottom edge, then slide the Wio in
   from the top, screen facing you, with the plug going down into the chamber, until it clicks. Lips
   on the left, right and bottom hold its face. A springy tongue in the back (top right, away from
   the three top buttons) snaps up behind its top edge. To take it out, push the tab above the tongue
   backwards with a thumb and slide the Wio up. The chamber is 24 mm deep: measure the plug's boot
   when the cable comes. If it is longer, change `PLUG`.
3. **The battery box.** Put the pack in, join the wires (below), and fix the box on with four
   M3 x 12 screws from behind. They cut their own thread in 2.6 mm holes in the grip. The batteries
   are behind screws on purpose: this is a children's toy. For a rechargeable pack, the notch in the
   box's bottom wall lets the two plugs sit outside the box. Then the pack can be unplugged and
   charged without taking the box off.

![The box pulled off the back](grip_exploded.jpg)

Left open on purpose: the top edge (three buttons), the left side between 10 and 47 mm from the top
(power switch and microSD), and the middle 54 mm of the bottom edge (both Grove ports and USB-C).

## Power: what can go in the box

The Wio has one power input, its USB-C port, and it expects about 5 V. Seeed's schematic
(`Wio-Terminal-SCH-v1.2.pdf`, page 3) feeds that 5 V to two parts:

- an **MP2161** step-down that makes the 3.3 V for everything. Monolithic Power's page gives
  "2.5V to 6V operating input range".
- an **AP2112K-3.3** regulator for the Bluetooth/Wi-Fi chip. Diodes Inc.'s datasheet gives 6.5 V
  absolute maximum, and tests it up to 6 V. Being a linear regulator, it needs a little over 3.3 V in
  (typically 250 mV more at its full 600 mA) to keep the wireless chip running.

Between the connector and those two there is only a resettable fuse (F1) and a 5 V surge clamp (D2,
CESDP0402UC5VB): no diode, so the pack's voltage reaches them almost as it is. By the datasheets
(none of this has been tried), **keep the pack between about 3.6 V and 5.5 V**:

| Pack | Voltage | Verdict |
|---|---|---|
| 3 x AA or AAA alkaline | 4.8 V new, 3.6 V when about four-fifths used | Good. The simplest choice. Below 3.6 V Bluetooth may drop out before the cells are flat. |
| 4 x AA or AAA NiMH (rechargeable) | about 5.6 V just off the charger, 4.8 V most of the time | At the limit: over the surge clamp's 5 V for the first minutes. Probably fine, not checked. |
| 3 x AA NiMH pack, 3.6 V (e.g. a toy car pack) | about 4.2 V charged, 3.6-3.7 V most of the time | Marginal all the way: right at what the Bluetooth regulator needs. Try it on the bench with the remote connected before printing round it. |
| 4 x AA or AAA alkaline | about 6.4 V new | **No.** Over 6 V |
| 2-cell Li-ion "7.4 V" (2 x 14500, 18650) | 8.4 V charged | **No**, not without a 5 V step-down module between pack and plug |

How long it lasts: not measured. The Wio's current with the screen on and Bluetooth running has not
been measured here.

## Wiring the pigtail to the pack

The cable is "USB C to 2 Pin Bare Wire" (a USB-C plug with two wires). The Wio already has the
5.1 kΩ resistors on its USB-C port that a plain 5 V supply needs (R1, R2 on the schematic), so two
wires are enough.

1. **Find + and −.** Before connecting anything to the Wio, touch a multimeter to the two wires and
   the plug's outer shell. The wire that beeps to the shell is −. Red is usually +, but check.
2. **Join like to like**: + to the pack's red, − to its black. Solder and heat-shrink each joint
   separately, or use a matching plug so the pack can come out: a pack with a black 2-pin "SM"
   plug needs an SM 2-pin socket lead; a small white 2-pin plug is usually JST-PH or XH (measure the
   pin spacing: 2.0 mm PH, 2.5 mm XH).
3. **Check before plugging in.** With the pack connected, the meter should read the pack's voltage
   on the pigtail, + on the + wire. Only then plug it into the Wio.
4. **A switch.** The Wio's own slide switch turns it off, but a pack left plugged in may still drain
   slowly. A holder with its own on/off switch is better.

**To flash the Wio, unplug the battery**: the USB-C port is the only one, and the computer's cable
goes in the same place.

## What is unproven

- **Thickness.** The product page says 12 mm. Seeed's drawings say 10.4 mm for the front shell and
  7.1 mm for the back one, overlapping, and show four round bosses on the back (Ø5, 1.7 mm). The grip
  allows 12.4 mm (`WIO_T` + 0.4) and has grooves for the bosses. Too loose or too tight in the fit
  test: change `WIO_T` or `CLEAR` in the script.
- **Positions** of the side switch, the top buttons and the bottom ports are read off Seeed's
  drawings (pictures of `Wio-Terminal-Main-V3.0-White-72x57x10.4mm.dxf`), not measured. The openings
  are left generous for that reason.
- **The catch**: a 1.6 mm tongue lying on the bed, the catch standing 1.0 mm above the pocket floor. Too stiff, or too weak to hold the Wio: change
  `TONGUE_T` or `CATCH`.
- **The plug chamber** (20 mm wide, 24 mm down) is sized for a straight plug with a short boot. A
  longer boot needs a bigger `PLUG`.
- **The battery box** is 62 x 50 x 18 inside (`BAY`), for a common 3 x AA side-by-side holder.
  Measure your pack, add 1-2 mm, and build again.

## Printing

- PLA or PETG, 0.2 mm layers, 3 walls, 20% infill. No supports: the lips are 1.6 mm ledges.
- The grip is 128 mm wide: it fits a 180 mm bed.
- The screw holes in the box are counterbored from the floor side, so the heads sit flush.

![The back, with the box on](grip_back.jpg)

## Licence

Made in this repo from Seeed's published drawings; MIT like the rest of the code.
