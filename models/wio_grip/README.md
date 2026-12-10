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
face and the lips. Not because the Wio is thinner: the lips lean in at 45 degrees and the pocket is
0.3 mm wider than the Wio each side, so its face's edge only meets a lip 0.3 mm above where the lip
starts (and a little more for a rounded edge). The lips now start 0.4 mm lower, leaving about
0.1 mm (`FACE_PLAY`).

**Where the Wio's numbers come from.** First from Seeed's drawings, then (after that fit test) from
a community STEP model of the Wio Terminal (made in 2020, not by Seeed, not kept in this repo). Its
outline (72 x 57), feet (Ø5 at 61 x 46) and button positions agree with Seeed's drawings, and its
40-pin socket and feet stand out about the same amount from the back, as on the real one. It gave:
corners 2.5 mm round (not 6.5 as read off the drawing), front to back 12.2 mm (back edge rounded about 1.5 mm, front edge square), feet 0.3 mm proud,
socket x ±25.6 and 11-16 mm below the top edge, 0.4 mm proud, power switch knob 14-23 mm below the
top edge and 0.6 mm proud. Put into the grip in Blender at points along the way in, the model
touches nothing but the catch.

| File | What it is for | Size | Prints |
|---|---|---|---|
| `fit_test.stl` | Just the pocket, the lips and the catch, with an open back: a fifth of the plastic | 86 x 66 x 17.8 | back down |
| `wio_grip.stl` | The grip: the Wio slides in from the top, handles either side, room for the USB-C plug below | 128 x 114 x 17.8 | back down |
| `battery_box.stl` | Slides onto the grip's back on two V rails and holds by magnets; takes a closed 3 x AA holder, with a window for its switch | 86 x 90 x 23.4 | floor down |
| `mount_test_grip.stl`, `mount_test_box.stl` | The bottom right corner of each: one groove, one rail, one magnet pair. Print these first to try the slide, the magnet pause and the hold | 18 x 36 x 5, 17 x 34 x 7.2 | as above |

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
   back (measured: 68.9 x 48.5 x 17.9 mm). Put the holder in the box with its lid towards the grip
   and its wires at the bottom; its switch shows through the window in the box floor. The space below
   the holder is for the wires: the pigtail comes through the slot into it, and the joint lies there.
   Set the box on the grip's back about 6 mm higher than where it ends up, so its two rails drop
   into the V grooves, and slide it down until it stops: the magnets pull it in. To take it off, push
   it up 6 mm and lift. The box comes off by hand, so the batteries stay behind the holder's own
   screw lid: keep that screw in (this is a children's toy).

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

- **Thickness.** The lips start leaning in 12.0 mm above the back plate, for a 12.2 mm Wio
  (`WIO_T`, `FACE_PLAY`; see fit test 2 above). The four feet and the 40-pin socket run in 1.8 mm channels (`GROOVE_D`; deeper than the model needs,
  because a photo of the real Wio shows the feet standing out more than the model's 0.3 mm); the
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
- **The battery box** is made from the holder's size (`HOLDER`, measured with calipers). It is as
  wide as the grip, with a low frame that keeps the holder in place, and 15 mm below the holder for
  the wires and the joint (the wire slot opens there). Where the switch sits on the holder's back
  (`SWITCH`: about 5 mm from the wire end, 10 mm in from one long edge) is read off a photo, so the
  window is 18 mm square. If it misses, change `SWITCH`. The rim steps down 2.2 mm under the tongue so
  the tongue can bend back, and the holder's lid stays 2.3 mm below the rim for the same reason.
- **How it holds.** Two V rails on the box (`RAIL_X`, `RAIL`) slide in V grooves in the grip's back
  (`GROOVE_H` deep, 0.3 mm play across); the grooves are 6 mm longer than the rails (`SLIDE`), and the
  bottom ends are the stop. Four pairs of 6 x 2 mm disc magnets (`MAGNETS`) pull the box in and keep
  it from sliding up. The rails only line the box up: a V cannot hook, and a channel that hooks
  would need bridges in the grip's back, so pulling the box off or sliding it up is resisted by the
  magnets alone. In Blender the box clears the grip at its place and all along the 6 mm slide, and
  a 68.9 x 48.5 x 17.9 block in the box touches nothing. How hard the magnets hold is not known:
  their faces end up about 1 mm apart (0.4 mm of plastic on each side and 0.2 of air), and the box
  carries about 85 g of holder and cells. Try `mount_test_*` first: the four pairs hold four times
  what one pair does. If too weak, make `MAG_SKIN` smaller (0.2 is one layer).
- **Which end the holder's wires come out of**, and where across that end, was not measured.

## Printing

- PLA or PETG, 0.2 mm layers, 3 walls, 20% infill. No supports: the lips are 1.6 mm ledges.
- The grip is 128 mm wide: it fits a 180 mm bed.
- **The magnets are sealed inside the print** and cannot be reached without breaking the part: loose
  magnets are a danger to small children (two swallowed ones can pull together through the gut).
  Each part needs a pause: in Bambu Studio's preview, find the first layer that closes over the
  round pockets, right-click the layer slider there and add a pause. That is the layer ending at
  2.8 mm on the grip and on `mount_test_grip`, 22.0 mm on the box and 5.8 mm on `mount_test_box`. At
  the pause, drop a magnet in each pocket and resume; the next layers bridge over them. The grip's
  magnets are held down by the steel print plate; put a small drop of superglue under each of the
  box's, so the nozzle cannot pick one up.
- **Which way round the magnets go:** stack all eight into one column, mark the top face of each
  with a pen, and put every one in dot up, in both parts. Then each pair pulls together.

![The back, with the box on](grip_back.jpg)

## Licence

Made in this repo from Seeed's published drawings and measurements taken off a community model of the
Wio; MIT like the rest of the code.
