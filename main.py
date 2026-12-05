import os

ENTRY = """Seven-Day Desk-Break Plan - 5 minutes max, no equipment. Move gently; stop if anything pinches.
Day 1, 10am (Neck): ear to shoulder 20s each side; chin to chest 15s; shoulder rolls 10x. 3 breaths in 4, out 6.
Day 2, 2pm (Eyes): palms over closed eyes 30s; look up-down 5x; left-right 5x; blink 20x. Neck tilt 20s each.
Day 3, 11am (Posture): shoulder-blade squeeze 5s x10; chin tuck 5s x5; stand, arch back 10s x2.
Day 4, 3pm (Breath): in 4, hold 4, out 6, 8 rounds. Shoulders relaxed. Eye rest 20s after.
Day 5, 10am (Chest/wrists): hands behind chair, chest open 20s x3; fingers pulled back 20s each hand; wrist circles 10x.
Day 6, 1pm (Legs): march in place 1 min; calf raises 15x; side bends 10x each side; stand tall 10s.
Day 7, 4pm (Mix): choose 4 moves you liked, 45s each, then 3 slow breaths, eyes closed 20s.
Each day: 20-20-20 - every 20 min, look 20 feet away 20s."""

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
path = os.path.join(out, "entry.txt")
with open(path, "w", encoding="utf-8") as f:
    f.write(ENTRY)
