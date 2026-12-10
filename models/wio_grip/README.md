# Handheld grip for the Wio Terminal remote

A gamepad-shaped holder for the [Wio Terminal remote](../../remotes/wio_remote/), with a battery box
on the back so the remote needs no USB cable. Units are millimetres.

![The grip with a stand-in Wio in it](grip_front.jpg)

**One fit test printed so far** (first version, 2026-12-10). It showed four things, now changed: the
40-pin socket on the Wio's back stands out as far as the feet and rubbed the back plate; the pocket's
round corners were rounder than the Wio's and stopped it short; the power switch reaches lower than
the side opening did; the flat lips strung where they overhang at the top corners.

**Fit test 2** (sizes from the STEP model, below; 2026-12-10): the Wio slid all the way in, the
socket, feet, switch and corners cleared, and the catch held. About 1 mm of play between the Wio's
face and the lips, so the lips came 0.4 mm closer (`FACE_GAP`). The grip and box are not printed
yet.

**Where the Wio's numbers come from.** First from Seeed's drawings, then (after that fit test) from
a community STEP model of the Wio Terminal (made in 2020, not by Seeed, not kept in this repo). Its
outline (72 x 57), feet (Ø5 at 61 x 46) and button positions agree with Seeed's drawings, and its
40-pin socket and feet stand out about the same amount from the back, as on the real one. It gave:
corners 2.5 mm round (not 6.5 as read off the drawing), front to back 12.0 mm, feet 0.5 mm proud,
socket x ±25.6 and 11-16 mm below the top edge, 0.6 mm proud, power switch knob 14-23 mm below the
top edge and 0.6 mm proud. Put into the grip in Blender at points along the way in, the model
touches nothing but the catch (and specks of its back 0.15 mm proud, inside the 0.4 mm spare).

| File | What it is for | Size | Prints |
|---|---|---|---|
| `fit_test.stl` | Just the pocket, the lips and the catch, with an open back: a fifth of the plastic | 86 x 66 x 17.8 | back down |
| `wio_grip.stl` | The grip: the Wio slides in from the top, handles either side, room for the USB-C plug below | 128 x 114 x 17.8 | back down |
| `battery_box.stl` | Screws onto the grip's back and holds a closed 3 x AA holder, with a window for its switch | 90 x 80 x 21.5 | floor down |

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
3. **The battery box.** It is made for a closed 3 x AA holder with a screw lid and a switch on its
   back (measured: 68.9 x 48.5 x 17.9 mm). Lay the pigtail's wires in the channel on the grip's back,
   from the slot across to the left (seen from the front). Put the holder in the box with its lid
   towards the grip and its wires at the bottom; its switch shows through the window in the box
   floor. The joint between the two leads goes in the lane beside the holder. Fix the box on with
   four M3 x 12 screws from behind. They cut their own thread in 2.6 mm holes in the grip. The
   batteries are behind two sets of screws on purpose: this is a children's toy.

![The box pulled off the back](grip_exploded.jpg)

Left open on purpose: the top edge (three buttons), the left side between 8 and 53 mm from the top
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
2. **Join like to like**: + to the pack's red, − to its black. Either solder and heat-shrink each
   joint, or keep the holder's plug so it can come out:
   - The holder's white 2-pin socket takes a plain 2.54 mm pin header (two pins snapped off a strip;
     measured 2.55 mm). Solder the pigtail's wires to the header's short ends, a small piece of
     heat-shrink over each pin.
   - **A bare header has no key and fits both ways round.** Plugged in backwards, the Wio gets −4.5 V.
     So once it is plugged in and checked (step 3), put one bigger piece of heat-shrink over the
     header *and* the white socket together. That holds them in the right way round and stops them
     pulling apart. Mark the red side of the header with a pen as well.
   - Other packs: a black 2-pin "SM" plug needs an SM 2-pin socket lead.
3. **Check before plugging in.** With the pack connected, the meter should read the pack's voltage
   on the pigtail, + on the + wire. Only then plug it into the Wio.
4. **The switch.** Use the holder's own switch, through the window in the box floor (a fingertip
   or a pen tip). The Wio's slide switch turns the Wio off, but whether it stops all drain from the
   pack is not known.

**To flash the Wio, unplug the battery**: the USB-C port is the only one, and the computer's cable
goes in the same place.

## What is unproven

- **Thickness.** The grip allows 12.0 mm (`WIO_T` + `FACE_GAP`) from the back plate to where the lips lean
  in at 45 degrees. The four feet and the 40-pin socket run in 1.8 mm channels (`GROOVE_D`; deeper than the model needs,
  because a photo of the real Wio shows the feet standing out more than the model's 0.5 mm); the
  socket's is 56 mm wide (it meets the feet grooves, no fin between) and reaches 18.5 mm down from the top edge (`HEADER`). The power switch's
  knob runs in a groove inside the left wall on the way in (`KNOB`), open to the top so nothing
  bridges over it.
- **Corners.** The pocket's corners follow the Wio's 2.5 mm (`POCKET_R`, + the 0.3 gap).
- **All of it is from the model**, not from calipers on a real Wio. The next fit test says whether
  the model is right.
- **The catch**: a 1.6 mm tongue, 32 mm long, lying on the bed; the catch stands 1.0 mm above the
  pocket floor. On the way in the 40-pin socket rides over the catch too, so the tongue bends back
  about 1.6 mm. Too stiff, or too weak to hold the Wio: change
  `TONGUE` (its root) or `CATCH`. The Wio also has brass threaded inserts in its back; two screws
  through the back plate would hold it without a catch, once their size and places are measured.
- **Screw holes for the Wio's own inserts.** The Wio has two threaded inserts in its back; the model
  puts them at x = ±30 mm on the side-to-side centre line (60 mm apart, in line with the feet). The
  back plate has 3.4 mm through holes there (`INSERTS`, `SCREW_D`), for a screw from behind,
  through the 1.6 mm floor of the feet groove. The thread size is not known yet: a placeholder for
  holding the Wio by screws instead of the catch, and for other mounts made from this pocket.
- **The plug chamber** (20 mm wide, 24 mm down) is sized for a straight plug with a short boot. A
  longer boot needs a bigger `PLUG`.
- **The battery box** is made from the holder's size (`HOLDER`, measured with calipers), plus a
  12 mm lane for the joint (`LANE`) and 7 mm below it for the wires. Where the switch sits on the
  holder's back (`SWITCH`: about 6 mm from the wire end, 10 mm in from one long edge) is read off a
  photo, so the window is 18 mm square. If it misses, change `SWITCH`. The box reaches 4 mm below the
  grip's middle and 13 mm up the back. Its rim steps down 1 mm under the tongue so the tongue can
  bend back.
- **Which end the holder's wires come out of**, and where across that end, was not measured. The
  7 mm at the bottom of the box is for them to turn into the lane.

## Printing

- PLA or PETG, 0.2 mm layers, 3 walls, 20% infill. No supports: the lips are 1.6 mm ledges.
- The grip is 128 mm wide: it fits a 180 mm bed.
- The screw holes in the box are counterbored from the floor side, so the heads sit flush. Each
  counterbore is capped by one 0.2 mm layer so it prints as a flat bridge: push the screw through it.

![The back, with the box on](grip_back.jpg)

## Licence

Made in this repo from Seeed's published drawings and measurements taken off a community model of the
Wio; MIT like the rest of the code.
