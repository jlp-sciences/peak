import json, sys
sys.path.insert(0, '.')
from batch1 import F as F1
from frames import FRAMES as F0
from batch2 import F as F2
from batch3 import F as F3
import importlib
for _m in ('batch4', 'batch5', 'batch6', 'batch7'):
    try: F3.update(importlib.import_module(_m).F)
    except ModuleNotFoundError: pass
from text2 import TEXT2
TEXT = {
 'bulgarian': ['Rear foot laces-down on a bench, front foot one long stride ahead, a dumbbell in each hand.', 'Drop straight down until the front thigh is level, then drive up through the front heel.', 'Front knee tracks over the toes, torso tall, rear knee comes close to the floor.', 'Builds single-leg strength and balance, and evens out left/right differences.'],
 'dbrow': ['Same-side knee and hand on the bench, back flat, other foot on the floor, dumbbell under the shoulder.', 'Pull the elbow towards the hip, squeeze 1 s, lower under control.', 'No twisting: shoulders stay square to the floor, neck in line with the back.', 'Strengthens the upper back and lats and improves posture; one arm at a time shows any imbalance.'],
 'pallof': ['Stand side-on to a cable set at chest height, feet hip-width, knees soft, handle held at the breastbone.', 'Press the handle straight out in front of you, pause 1–2 s, bring it back to the chest.', "The cable pulls you sideways: don't let hips or shoulders turn towards it. Then switch sides.", 'Builds anti-rotation core strength that stabilises the trunk and protects the lower back.'],
 'pogo': ['Feet hip-width, knees and hips bent as in your ready position, weight on the balls of the feet.', 'Bounce quickly off the floor using mainly the ankles, knees staying bent.', "Shortest possible ground contact; don't stand up between bounces.", 'Develops ankle stiffness and reactive spring for fast footwork.'],
 'skater': ['Balance on the right leg in a quarter squat.', 'Push off sideways, land on the left leg and stick the landing low for 2 s.', 'Land softly on the whole foot, knee over the toes, hips square.', 'Builds lateral power and landing control, and protects knees and ankles in side-to-side moves.'],
 'accel10': ['Ready stance: feet wide, knees bent, weight forward.', 'Drive the first step hard and sprint 10 m, then walk back.', 'Lean forward and push the ground back; recover fully between reps.', 'Trains the first-step quickness that starts every movement.'],
 'isosquat': ['Bar in a rack under the safety pins, set at your ready-position depth; get under it as for a squat.', 'Push up into the pins as hard as you can for 5 s, then relax.', 'Brace the trunk and breathe out slowly; stop if the back rounds.', 'Builds maximal strength at a chosen joint angle with little fatigue.'],
 'squat': ['Bar on the upper back, feet shoulder-width, toes slightly out.', 'Sit down between the heels until the thighs are level, then stand up.', 'Chest up, knees follow the toes, heels stay down; take 3 s on the way down.', 'Builds overall leg and hip strength and bone density.'],
 'kickstand': ['Front foot flat, back foot a step behind on its toes, for balance only; dumbbells in hand.', 'Push the hips back and lower the weights along the front leg, then stand up.', 'Flat back, slight bend in the front knee, most of the weight on the front leg.', 'Strengthens hamstrings and glutes one side at a time, with less balance demand than a single-leg RDL.'],
 'latlunge': ['Feet wide apart, a dumbbell held at the chest.', 'Sit into one hip, bending that knee with the other leg straight, then push back to the centre.', 'Hips back, chest up, working knee over the toes, both feet flat.', 'Strengthens hips and inner thighs and improves lateral mobility.'],
 'suitcase': ['Pick up one heavy dumbbell beside you and stand tall.', 'Walk 30 m with steady steps, then switch hands.', "Don't lean towards or away from the weight; shoulders stay level.", 'Strengthens grip and the side of the core, for better posture and trunk stability.'],
 'sideplank': ['Lie on your side, forearm under the shoulder, legs stacked.', 'Lift the hips until the body forms a straight line and hold.', "Don't let the hips sag or roll forward; push the floor away.", 'Strengthens the obliques and hip muscles that stabilise the trunk sideways.'],
}
FR = dict(F0); FR.update(F1); FR.update(F2); TEXT.update(TEXT2)
NO_DRAW = {'bikesprint', 'rowsprint', 'ttgames', 'aerobic', 'jumprope'}  # cardio: no drawings
out = {k: {'setup': t[0], 'move': t[1], 'key': t[2], 'benefit': t[3], 'frames': [] if k in NO_DRAW else FR[k]} for k, t in TEXT.items()}
for k, fr in F3.items():  # drawings for exercises whose text lives in library.js
    if k in out: out[k]['frames'] = fr
    else: out[k] = {'frames': fr}
js = '/* Peak — exercise guides: start/finish frames (SVG, 340×230) and short descriptions. Generated. */\n'
js += 'const GUIDE_DEFS = \'<defs><marker id="ah" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#F2F4F7"/></marker></defs>\';\n'
for v in out.values():
    v['frames'] = [[l, s.replace('<defs><marker id="ah" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#F2F4F7"/></marker></defs>', '')] for l, s in v['frames']]
js += 'const GUIDES = ' + json.dumps(out, ensure_ascii=False, indent=1) + ';\n'
open('/home/claude/peak/js/guides.js', 'w').write(js)
print(len(out), 'guides')
