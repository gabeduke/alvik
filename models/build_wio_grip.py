"""Builds a printable handheld grip for the Seeed Wio Terminal remote (models/wio_grip/*.stl, mm).

    /Applications/Blender.app/Contents/MacOS/Blender -b --python models/build_wio_grip.py
    ... -- --preview DIR      also renders PNGs into DIR (a stand-in Wio in the grip, front and back)

  wio_grip       gamepad-shaped frame: the Wio slides in from the top under three lips, a springy
                 tongue clicks in behind its top edge; room under it for a USB-C plug
  battery_box    screws onto the grip's back with four M3 x 12 screws; holds the battery holder
  fit_test       just the Wio pocket with a thin back: print this first to check the fit

Axes: x across the Wio (its right = +x), y up its face (its top edge = +y), z out of the screen.
The grip prints back down (z = 0 on the bed), the box floor down. See models/wio_grip/README.md.
"""
import bpy, bmesh, os, sys
from math import pi, cos, sin, sqrt
from mathutils import Matrix, Vector

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from build_grove_holders import obj_from, box, cyl, add, cut, check

OUT = os.path.join(HERE, "wio_grip")

# ---------- the Wio Terminal ----------
# From a community STEP model of it (2020, checked against Seeed's drawings and the first fit test;
# see the README). Wio axes as below; the Wio's middle at x = y = 0, its back at z = BACK_T.
WIO_W, WIO_H = 72.0, 57.0       # outline
WIO_R = 2.5                     # corner radius (the model; Seeed's "6.50" on the drawing is not it)
WIO_T = 12.2                    # front face to back face. Its back edge is rounded (about R1.5), its
                                # front edge square in the model
FEET = (61.0, 46.0)             # four round feet on the back, Ø5, 0.3 proud (the model) at x, y = +-30.5, +-23
HEADER = (28.0, 18.5)           # the 40-pin socket: x +-25.6, 11-16 mm below the top edge, 0.4 proud.
                                # Its channel: half width, and how far down from the top edge it reaches
BUTTONS_X = (-28.1, 6.1)        # the three top buttons, from the left: 7.9 .. 40.7 mm
SIDE_CUT = (8.0, 53.0)          # left edge: power switch (14-23 mm down) and microSD (about 31-45),
                                # mm down from the top edge
KNOB = (4.3, 9.3, 0.6)          # the power switch's knob: from the back (z), and how far it stands out
INSERTS = (30.0, 0.0)           # two threaded inserts in the back (the model: 3 mm bore in a 4 mm step,
                                # ~1.1 deep) at x = +-30, y = 0. Thread size not known yet
FOOT_W = 2.9                    # half width of the feet grooves: Ø5 feet + 0.4 each side
SCREW_D = 3.4                   # through holes for them: an M3 (or smaller) screw from the back
PORTS_X = 27.0                  # bottom edge: Grove (x +-11.7..23.8), USB-C (+-4.9), Grove

# ---------- the grip ----------
CLEAR = 0.3                     # gap round the Wio on each side
BACK_T = 3.4                    # back plate
GROOVE_D = 1.8                  # channels for the feet and the 40-pin socket (0.3 and 0.4 proud in the
                                # model; a photo of the real one suggests more, so deeper)
POCKET_R = WIO_R + CLEAR        # pocket corners follow the Wio's
LIP = 1.6                       # how far the lips reach over the Wio's face (the screen starts 2.9 in)
LIP_T = 0.8                     # flat top of the lips, above their 45-degree underside
PX = WIO_W / 2 + CLEAR          # pocket half width
PY0 = -WIO_H / 2 - CLEAR        # pocket bottom (the Wio's middle is at y = 0 when seated)
FACE_PLAY = 0.1                 # play between the Wio's face and the lips. The lips lean in at 45 degrees
                                # from PZ1 and the pocket is CLEAR wider than the Wio, so the face's edge
                                # meets a lip CLEAR above PZ1 (more if that edge is rounded: + 0.59 x its
                                # radius). Fit test 2 started the lips 0.2 above the face: ~1 mm of play
PZ1 = BACK_T + WIO_T - CLEAR + FACE_PLAY   # where the lips start to lean in
T = PZ1 + LIP + LIP_T                 # whole grip thickness
BODY_X, BODY_TOP, BODY_BOT, BODY_R = 43.0, 30.0, -60.0, 4.0   # small R keeps the top posts thick
HANDLE = ((40.0, -38.0), (50.0, -66.0), 14.0)   # each handle: a rounded bar between two points
CHAMFER = 1.5
PLUG = (10.0, -53.0)            # chamber for the USB-C plug: half width, bottom
GROVE_BOT = -40.0               # the Grove chamber either side goes down to here
WIRE = (4.0, -53.0, -44.0)      # slot through the back for the battery wires: half width, y0, y1
TONGUE = (10.0, 24.0, -2.0)     # springy catch behind the top edge: x0, x1, root y (long: the
                                # 40-pin socket rides over the catch on the way in, ~1.6 mm)
TONGUE_T = BACK_T - GROOVE_D     # 1.6: the socket channel runs over it
CATCH = 1.0                     # how high the catch stands above the back plate

# ---------- the battery box: slides on along two V rails and is held by four pairs of magnets ----------
# Measured: a closed 3 x AA holder with a screw lid, 68.9 x 48.5 x 17.9, switch on its back face.
# It stands with its long side up the grip, lid towards the grip, wires out of its bottom end.
HOLDER = (48.5, 68.9, 17.9)     # across, up, deep
HOLDER_Y0 = -42.8               # its bottom (wire) end: above the wire slot, so the wires have room below
BOX_TOP = HOLDER_Y0 + HOLDER[1] + 1.7 + 2.0   # outside, in grip y (the box is as wide as the grip)
BOX_R, BOX_ROUND = 6.0, 3.0     # corners seen from behind, and the rounded edge round its floor (its
                                # lower half is a 45-degree chamfer: a round edge on the bed would sag)
BOX_WALL, BOX_FLOOR = 2.0, 2.0
BOX_DEEP = HOLDER[2] + 2.3      # inside: the holder's lid stays 2.3 below the rim, out of the tongue's way
                                # (and the rim lands on a 0.2 mm layer: 22.2 with the floor)
SWITCH = (HOLDER[0] / 2 - 10.0, HOLDER_Y0 + 5.0, 18.0)   # window in the box floor over the holder's
                                # switch (about 5 mm from its wire end, 10 mm in from one long edge): x, y, size
MAGNET = (6.0, 2.0)             # disc magnets, diameter x thickness
MAG_D, MAG_DEEP = 6.3, 2.2      # their pockets
MAG_SKIN = 0.4                  # plastic over each magnet: they are sealed in during the print (a pause),
                                # so a child can never get one out. Both parts' pockets close on a 0.2 layer
MAGNETS = [(sx * 37.5, 22.0) for sx in (-1, 1)] + [(sx * 34.0, -52.0) for sx in (-1, 1)]
RAIL_X = 39.0                   # the V rails (on the box rim) and V grooves (in the grip's back)
RAIL = (-40.0, 11.0)            # where the box's rails run, in grip y, with the box in place
SLIDE = 6.0                     # the box goes on this far up, then slides down onto its magnets
RAIL_H, GROOVE_H = 1.2, 1.6     # rail height / groove depth; both 45-degree V's, so nothing bridges
                                # (0.3 mm play across, 0.2 square to the faces)

def rounded(core, r, n=96):
    """Outline of a convex polygon (its corners 'core') grown by r: a rounded shape, CCW."""
    pts = []
    for k in range(n):
        a = 2 * pi * k / n
        d = (cos(a), sin(a))
        v = max(core, key=lambda p: p[0] * d[0] + p[1] * d[1])
        pts.append((v[0] + r * d[0], v[1] + r * d[1]))
    return pts


def slab(core, r, z0, z1, c=CHAMFER, n=96, rings=None):
    """A rounded convex plate from z0 to z1 with its front and back edges chamfered by c.
    rings: instead, a list of (z, radius) going up."""
    rings = rings or ([(z0, r - c), (z0 + c, r), (z1 - c, r), (z1, r - c)] if c else [(z0, r), (z1, r)])
    bm = bmesh.new()
    loops = [[bm.verts.new((x, y, z)) for x, y in rounded(core, rr, n)] for z, rr in rings]
    bm.faces.new(loops[0])
    bm.faces.new(loops[-1])
    for lo, hi in zip(loops, loops[1:]):
        for k in range(n):
            j = (k + 1) % n
            bm.faces.new((lo[k], lo[j], hi[j], hi[k]))
    return obj_from(bm)


def prism_x(pts, x0, x1):
    """A (y, z) outline pulled out along x."""
    bm = bmesh.new()
    a = [bm.verts.new((x0, y, z)) for y, z in pts]
    b = [bm.verts.new((x1, y, z)) for y, z in pts]
    bm.faces.new(a)
    bm.faces.new(b)
    for i in range(len(pts)):
        j = (i + 1) % len(pts)
        bm.faces.new((a[i], a[j], b[j], b[i]))
    return obj_from(bm)


def prism_y(pts, y0, y1):
    """An (x, z) outline pulled out along y."""
    bm = bmesh.new()
    a = [bm.verts.new((x, y0, z)) for x, z in pts]
    b = [bm.verts.new((x, y1, z)) for x, z in pts]
    bm.faces.new(b)
    bm.faces.new(list(reversed(a)))
    for i in range(len(pts)):
        j = (i + 1) % len(pts)
        bm.faces.new((a[i], b[i], b[j], a[j]))
    obj = obj_from(bm)
    bm2 = bmesh.new()
    bm2.from_mesh(obj.data)
    bmesh.ops.recalc_face_normals(bm2, faces=bm2.faces)
    bm2.to_mesh(obj.data)
    bm2.free()
    return obj


def box_mount_cuts():
    """In the grip's back: the two V grooves the box's rails slide in, and the magnet pockets, closed
    on both sides (the magnets go in at a pause; the layers above bridge over them)."""
    h = GROOVE_H
    grooves = [prism_y([(c - h - 1, -1), (c + h + 1, -1), (c + h, 0), (c, h), (c - h, 0)],
                       RAIL[0], RAIL[1] + SLIDE) for c in (-RAIL_X, RAIL_X)]
    mags = [cyl(x, y, MAG_D / 2, MAG_SKIN, MAG_SKIN + MAG_DEEP, 48) for x, y in MAGNETS]
    return grooves + mags


def pocket_cuts(top=BODY_TOP + 10):
    """Everything taken out of the grip round the Wio."""
    r = POCKET_R
    core = [(-PX + r, PY0 + r), (PX - r, PY0 + r), (PX - r, top), (-PX + r, top)]
    pocket = slab(core, r, BACK_T, PZ1, c=0)
    # the lips lean in at 45 degrees: they print without support and meet the Wio's rounded edge
    window = slab(core, r, 0, 0, rings=[(PZ1 - 0.01, r), (PZ1 + LIP, r - LIP), (T + 1, r - LIP)])
    ys = [WIO_H / 2 - s for s in SIDE_CUT]
    side = box(-BODY_X - 1, -PX + LIP + 1, ys[1], ys[0], BACK_T, T + 1)   # lip and all
    ports = box(-PORTS_X, PORTS_X, GROVE_BOT, PY0 + 2, BACK_T, T + 1)
    plug = box(-PLUG[0], PLUG[0], PLUG[1], PY0 + 2, BACK_T, T + 1)
    feet = [box(sx * FEET[0] / 2 - FOOT_W, sx * FEET[0] / 2 + FOOT_W, -FEET[1] / 2 - 3.6, top,
                BACK_T - GROOVE_D, BACK_T + 0.1) for sx in (-1, 1)]
    header = box(-HEADER[0], HEADER[0], WIO_H / 2 - HEADER[1], top, BACK_T - GROOVE_D, BACK_T + 0.1)
    # no lips above the Wio's top edge: there they would only overhang the rounded-off corners
    above = box(-PX, PX, WIO_H / 2 + CLEAR, top, PZ1 - 0.01, T + 1)
    knob = box(-PX - KNOB[2] - 0.6, -PX + LIP + 1, ys[0] - 1, top, BACK_T + KNOB[0] - 0.5, T + 1)   # open to the top: no roof to bridge
    mounts = [cyl(sx * INSERTS[0], INSERTS[1], SCREW_D / 2, -1, BACK_T + 1, 32) for sx in (-1, 1)]
    return [pocket, window, side, ports, plug, header, above, knob] + feet + mounts


def tongue_cuts():
    """Two slots and a thinner back make a springy tongue at the top right (clear of the buttons).
    It is thinned from the pocket side, so it still lies on the print bed."""
    x0, x1, root = TONGUE
    slots = [box(x - 1.2, x, root, BODY_TOP + 1, -1, BACK_T + 0.1) for x in (x0, x1 + 1.2)]
    thin = box(x0 - 0.1, x1 + 0.1, root + 3, BODY_TOP + 1, TONGUE_T, BACK_T + 0.1)
    return slots + [thin]


def tongue_adds():
    """A tab to push it back with a thumb, and the catch that stops the Wio sliding out."""
    x0, x1, _ = TONGUE
    top = WIO_H / 2 + CLEAR
    tab = box(x0, x1, BODY_TOP - 1, BODY_TOP + 4, 0, TONGUE_T)
    catch = prism_x([(top, TONGUE_T - 0.1), (BODY_TOP + 4, TONGUE_T - 0.1), (top + 0.6, BACK_T + CATCH),
                     (top, BACK_T + CATCH)], x0 + 1, x1 - 1)
    return [tab, catch]


def outline():
    (ax, ay), (bx, by), hr = HANDLE
    r = BODY_R
    body = slab([(-BODY_X + r, BODY_BOT + r), (BODY_X - r, BODY_BOT + r), (BODY_X - r, BODY_TOP - r),
                 (-BODY_X + r, BODY_TOP - r)], r, 0, T)
    handles = [slab([(s * ax, ay), (s * bx, by)], hr, 0, T) for s in (-1, 1)]
    return add(body, handles)


def wio_grip():
    g = cut(outline(), pocket_cuts() + tongue_cuts())
    g = add(g, tongue_adds())
    wire = box(-WIRE[0], WIRE[0], WIRE[1], WIRE[2], -1, BACK_T + 1)
    return cut(g, box_mount_cuts() + [wire])


def fit_test():
    """The pocket, lips, catch and feet grooves of the grip, with most of the back taken away."""
    g = cut(outline(), pocket_cuts() + tongue_cuts())
    g = add(g, tongue_adds())
    away = [box(-200, 200, -200, PY0 - 3.0, -1, T + 1),             # everything below the pocket
            box(-200, -BODY_X, -200, 200, -1, T + 1), box(BODY_X, 200, -200, 200, -1, T + 1)]
    window = box(-FEET[0] / 2 + FOOT_W + 1.2, TONGUE[0] - 3, PY0 + 8, WIO_H / 2 - 8, -1, BACK_T + 1)
    return cut(g, away + [window])


def battery_box():
    """Open towards the grip, rim at z = 0, floor at z = -(BOX_DEEP + BOX_FLOOR). As wide as the grip;
    rounded corners and a rounded floor edge; V rails on the rim and magnet pockets in four posts."""
    w, z0 = BOX_WALL, -(BOX_DEEP + BOX_FLOOR)
    x1, yb, yt = BODY_X, BODY_BOT, BOX_TOP
    R, F = BOX_R, BOX_ROUND
    core = [(-x1 + R, yb + R), (x1 - R, yb + R), (x1 - R, yt - R), (-x1 + R, yt - R)]
    c = F * (1 - cos(pi / 4))
    rings = [(z0, R - 2 * c)] + [(z0 + F * (1 - cos(a)), R - F + F * sin(a)) for a in [k * pi / 16 for k in range(4, 9)]]
    shell = slab(core, R, 0, 0, rings=rings + [(-0.5, R), (0, R - 0.5)], n=96)
    ri = R - w                                   # inside, with a 45-degree fillet at the floor
    inside = slab(core, ri, 0, 0, rings=[(z0 + w, ri - 1.5), (z0 + w + 1.5, ri), (1, ri)], n=96)
    b = cut(shell, [inside])
    # a ledge inside each side wall carries the rail; its underside leans in at 45 degrees
    xi = x1 - w
    d = xi + 0.2 - (RAIL_X - 2.0)
    ledges = [prism_y([(s * (RAIL_X - 2.0), 0), (s * (xi + 0.2), 0), (s * (xi + 0.2), -d)],
                      yb + w + 2, yt - w - 2) for s in (-1, 1)]
    h = RAIL_H
    rails = [prism_y([(c - h - 0.1, 0), (c + h + 0.1, 0), (c + 0.1, h), (c - 0.1, h)], RAIL[0], RAIL[1])
             for c in (-RAIL_X, RAIL_X)]
    # posts for the magnets, from the floor up to the rim, joined to the walls
    posts = []
    for x, y in MAGNETS:
        s = 1 if x > 0 else -1
        y0, y1 = (y - 4.4, yt - w + 0.5) if y > 0 else (yb + w - 0.5, y + 4.4)
        posts.append(box(min(x - s * 4.4, s * (xi + 0.5)), max(x - s * 4.4, s * (xi + 0.5)), y0, y1, z0 + 1, 0))
    # a low frame that keeps the holder in place; gaps at its bottom end for the wires and the window
    hx, hy0, hy1 = HOLDER[0] / 2 + 0.5, HOLDER_Y0 - 0.5, yt - w
    fz0, fz1 = z0 + 1, z0 + w + 8.0
    frame = [box(-hx - 1.6, -hx, hy0 - 1.6, hy1, fz0, fz1), box(hx, hx + 1.6, hy0 - 1.6, hy1, fz0, fz1),
             box(-hx - 1.6, -hx + 10, hy0 - 1.6, hy0, fz0, fz1)]
    sx, sy, ss = SWITCH
    if sx + ss / 2 + 0.6 < hx - 2:
        frame.append(box(sx + ss / 2 + 0.6, hx + 1.6, hy0 - 1.6, hy0, fz0, fz1))
    # posts and ledges join the walls but stop at the walls' middle, so nothing pokes out at a corner
    def outside():
        half = slab(core, R - w / 2, 0, 0, c=0, n=96, rings=[(z0 - 1, R - w / 2), (1, R - w / 2)])
        return cut(box(-200, 200, -200, 200, z0 - 0.5, 0.5), [half])
    posts = [cut(p, [outside()]) for p in posts]
    ledges = [cut(l, [outside()]) for l in ledges]
    b = add(b, ledges + rails + posts + frame)
    r = MAG_D / 2
    pockets = [cyl(x, y, r, -MAG_SKIN - MAG_DEEP, -MAG_SKIN, 48) for x, y in MAGNETS]   # sealed, as in the grip
    window = box(sx - ss / 2, sx + ss / 2, sy - ss / 2, sy + ss / 2, z0 - 1, z0 + w + 0.1)
    x0, x1t, _ = TONGUE                  # the rim steps down where the tongue bends back over it
    relief = box(x0 - 1, x1t + 1, yt - w - 0.1, yt + 1, -2.2, 1)
    return cut(b, pockets + [window, relief])

def stand_in_wio():
    """A plain block the size of the Wio, for the pictures only."""
    r = WIO_R
    hx, hy = WIO_W / 2, WIO_H / 2
    core = [(-hx + r, -hy + r), (hx - r, -hy + r), (hx - r, hy - r), (-hx + r, hy - r)]
    w = slab(core, r, BACK_T, BACK_T + WIO_T, c=0.8)
    screen = box(-hx + 2.92, -hx + 2.92 + 60.38, hy - 3.2 - 42.88, hy - 3.2, BACK_T + WIO_T - 0.2,
                 BACK_T + WIO_T + 0.1)
    stick = cyl(-hx + 49.7, hy - 41.0, 3.5, BACK_T + WIO_T, BACK_T + WIO_T + 3)
    buttons = [box(BUTTONS_X[0] + i * 13.0, BUTTONS_X[0] + i * 13.0 + 8.15, hy, hy + 1.2,
                   BACK_T + 5, BACK_T + 8) for i in range(3)]
    plug = box(-6, 6, -hy - 20, -hy, BACK_T + 3, BACK_T + 9.5)
    return w, screen, stick, buttons, plug


# a corner of each, to try the rail, the magnet pause and how hard one pair holds before printing both
TEST_AREA = (26.0, 44.0, -62.0, -26.0)          # x0, x1, y0, y1: the grip's bottom right, round MAGNETS[3]


def _keep(ob, z0, z1):
    x0, x1, y0, y1 = TEST_AREA
    away = [box(-200, x0, -200, 200, z0 - 50, z1 + 50), box(x1, 200, -200, 200, z0 - 50, z1 + 50),
            box(-200, 200, -200, y0, z0 - 50, z1 + 50), box(-200, 200, y1, 200, z0 - 50, z1 + 50),
            box(-200, 200, -200, 200, z0 - 50, z0), box(-200, 200, -200, 200, z1, z1 + 50)]
    return cut(ob, away)


def mount_test_grip():
    """The grip's back plate round one groove and one magnet, 5 mm thick."""
    return _keep(wio_grip(), -1, 5.0)


def mount_test_box():
    """The box's rim round one rail and one magnet, 6 mm deep (its pocket closes 5.6 mm up)."""
    return _keep(battery_box(), -6.0, 5)


PARTS = {"wio_grip": wio_grip, "battery_box": battery_box, "fit_test": fit_test,
         "mount_test_grip": mount_test_grip, "mount_test_box": mount_test_box}


def pictures(made, out):
    scene = bpy.context.scene
    scene.render.engine = 'BLENDER_WORKBENCH'
    scene.display.shading.light, scene.display.shading.show_cavity = 'STUDIO', True
    scene.display.shading.color_type = 'OBJECT'
    scene.render.resolution_x, scene.render.resolution_y = 1400, 1100
    cam = bpy.data.objects.new("Cam", bpy.data.cameras.new("Cam"))
    scene.collection.objects.link(cam)
    scene.camera = cam
    cam.data.type, cam.data.ortho_scale = 'ORTHO', 190
    grip, boxx = made["wio_grip"][0], made["battery_box"][0]
    for n in ("fit_test", "mount_test_grip", "mount_test_box"):
        made[n][0].hide_render = True
    grip.color, boxx.color = (0.95, 0.55, 0.1, 1), (0.2, 0.45, 0.85, 1)
    w, screen, stick, buttons, plug = stand_in_wio()
    w.color, screen.color, stick.color, plug.color = (0.15, 0.15, 0.17, 1), (0.1, 0.3, 0.6, 1), \
        (0.5, 0.5, 0.5, 1), (0.85, 0.85, 0.85, 1)
    for b in buttons:
        b.color = (0.5, 0.5, 0.5, 1)

    def shot(name, loc, aim=(0, -22, 0)):
        cam.location = loc
        cam.rotation_euler = (Vector(aim) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
        scene.render.filepath = os.path.join(out, name)
        bpy.ops.render.render(write_still=True)

    shot("grip_front.png", (90, -160, 200))
    shot("grip_back.png", (-110, -150, -190))
    boxx.location.z = -45                                       # pulled off to show inside
    shot("grip_exploded.png", (-60, -200, -110), (0, -22, -20))


if __name__ == "__main__" and bpy.app.background:
    bpy.ops.wm.read_factory_settings(use_empty=True)
    os.makedirs(OUT, exist_ok=True)
    made = {}
    for name, fn in PARTS.items():
        ob = fn()
        ob.name = ob.data.name = name
        made[name] = (ob, check(ob))
    for name, (ob, vol) in made.items():
        dz = -min(v.co.z for v in ob.data.vertices)
        ob.data.transform(Matrix.Translation((0, 0, dz)))           # bed at z = 0
        bpy.ops.object.select_all(action='DESELECT')
        ob.select_set(True)
        bpy.ops.wm.stl_export(filepath=os.path.join(OUT, name + ".stl"), export_selected_objects=True)
        d = ob.dimensions
        print("%-12s %5.1f x %5.1f x %4.1f mm  %5.1f cm3" % (name, d.x, d.y, d.z, vol / 1000))
        ob.data.transform(Matrix.Translation((0, 0, -dz)))          # back in place for the pictures
    if "--preview" in sys.argv:
        pictures(made, sys.argv[sys.argv.index("--preview") + 1])
