"""Where every piece of the bedding goes. Imported by build.py. Sizes are in metres. The underside of the mattress is at Z = 0, and the head is at +X."""
import json, math, os
import live
from live import Live, choose, derive, frame, least, most, number, when_less, whole
NAME = 'Bedding'; START = json.loads(os.environ.get('BEDDING', '{}'))   # other starting settings, for the ready-made files
def control(name, letter, value, *a, **k): return live.control(name, letter, START.get(name, value), *a, **k)
X, Y, Z = (1, 0, 0), (0, 1, 0), (0, 0, 1); BACK, FRONT, DOWN = (-1, 0, 0), (0, -1, 0), (0, 0, -1)
LONG = control('Mattress length', 'L', 2.032, 1.80, 2.20); WIDE = control('Mattress width', 'W', .914, .75, 1.55); HIGH = control('Mattress height', 'H', .178, .10, .35)
BACK = control('Turned back', 'B', .75, .30, 1.60, tip='How much of the comforter is folded down'); MESS = control('Rumpled', 'R', .5, 0., 1.5, 'NONE'); SKEW = control('Crooked', 'K', .15, -1., 1., 'NONE', 'How far from straight the comforter lies'); FULL = control('Comforter thickness', 'T', .046, .02, .08)
HEADS = control('Pillows', 'N', 1, 0, 2, 'NONE'); COVER = control('Comforter colour', 'C', 0, 0, 5, 'NONE', '0 navy plaid, 1 green plaid, 2 blue stripes, 3 burgundy, 4 grey, 5 cream'); SHEETS = control('Sheet colour', 'S', 0, 0, 3, 'NONE', '0 white, 1 light blue, 2 cream, 3 grey')
FRONTS = ('Navy plaid cotton', 'Green plaid cotton', 'Blue striped cotton', 'Burgundy cotton', 'Grey jersey', 'Cream cotton'); BACKS = ('Navy jersey', 'Green cotton', 'Light blue cotton', 'Burgundy cotton', 'Grey jersey', 'Cream cotton'); WHITES = ('White cotton', 'Light blue cotton', 'Cream cotton', 'Grey jersey')
MATERIALS = {'cotton-fabric/Cotton fabric': sorted({*FRONTS, *BACKS, *WHITES})}; GROUPS = {'mattress/Mattress': ['Mattress'], 'bed-cover/Bed cover': ['Bed cover'], 'pillow/Pillow': ['Pillow']}; OUTLINES = {}; MOVING = []
CLOTH = {'Comforter colour': COVER, 'Sheet colour': SHEETS}; dress = [('Bedding colours', CLOTH)]; TOP = derive('TT', HIGH + .003); LAID = 2.286   # the comforter's own length
OVER = derive('OV', TOP + when_less(BACK, .62, FULL * 2.3 + .012, .004))   # pillows lie on the comforter when it reaches the head


def pieces():
    out = [dict(name='fitted sheet', group='Mattress', set=dict(Length=LONG - .004, Width=WIDE - .004, Height=HIGH + .004, Piping_width=.001, Vents=0, Springs_show=0., Puckers=.6, Creases=.6, Dip=.009, Edge_wear=.2, Dirt=0., Seed=1), mat={'Top cover': WHITES[0], 'Side cover': WHITES[0], 'Piping': WHITES[0], 'Vent': WHITES[0]}, at=frame(X, Y, (0, 0, -.001)), then=dress)]
    out.append(dict(name='flat sheet', group='Bed cover', set=dict(Width=WIDE + .74, Length=when_less(BACK, .62, LONG - .06, LONG - .30), Thickness=.0014, Quilting='None', Mattress_width=WIDE + .013, Mattress_length=LONG + .008, Edge_roundness=.040, Foot_overhang=-.02, Turned_back=0., Sideways=.01, Turned=0., Folds=.14, Rumpled=.10 + MESS * .55, Seed=3), mat={'Front': WHITES[0], 'Back': WHITES[0]}, at=frame(X, Y, (0, 0, TOP + .004)), then=dress))
    out.append(dict(name='comforter', group='Bed cover', set=dict(Width=WIDE + .813, Length=LONG + .254, Thickness=FULL, Mattress_width=WIDE + .020, Mattress_length=LONG + .010, Edge_roundness=.055, Foot_overhang=-.045, Turned_back=BACK, Sideways=SKEW * .10, Turned=SKEW * .06, Folds=.9, Rumpled=.10 + MESS, Seed=3), mat={'Front': FRONTS[0], 'Back': BACKS[0]}, at=frame(X, Y, (0, 0, TOP + .009)), then=dress))
    for i, (s, turn, away) in enumerate(((1, .06, 0.), (2, -.10, -.03))): out.append(dict(name=f'pillow {i + 1}', group='Pillow', set=dict(Seed=s, Dent=.3 + .5 * i, Wrinkles=.5 + MESS * .4, Fullness=.15), mat={'Cover': WHITES[0]}, at=frame((math.sin(turn), -math.cos(turn), 0), (math.cos(turn), math.sin(turn), 0), (LONG / 2 - .27 + away, (i * -.03) + .03, OVER + i * .100)), show=choose(i, HEADS, 1, 0), then=dress))
    return out


def own_groups(got, mats):
    import finish; return [finish.build('Bedding colours', mats, [('Sheet colour', WHITES), ('Comforter colour', FRONTS), ('Comforter colour', BACKS)])]
