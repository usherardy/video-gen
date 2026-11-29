#!/usr/bin/env python3
"""Turn the chosen voiceover take's word timings into timeline.json (the picture is cut to the voice).

python3 audio/vo_timeline.py [A|B]     (run from the film's folder)

Reads vo/words_<take>.json (ElevenLabs Scribe word timings) and writes, into timeline.json:
  vo.take / vo.offset, lines.l1..l18 {t0, t1, text}, words.<cue> (film seconds), duration.
The take is used whole and untouched (natural delivery); it starts `OFFSET` seconds into the film.
"""
import json, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
OFFSET = 0.5          # the opening image is already moving before the first word
TAIL = 3.4            # hold on the signature after "Not fed." (fade to black inside it)

LINES = [  # the official script, one entry per on-screen beat (line 10 of the script is split in two)
    "Fashion was never meant to look the same on everyone.",
    "Yet somewhere between endless scrolling, sponsored posts, and repetitive recommendations, we stopped discovering and started following.",
    "We believe fashion should be more personal. More expressive. More you.",
    "Introducing DECRU.",
    "A new way to experience fashion.",
    "Discover fashion brands from around the world, curated around your taste, your style, and where you are.",
    "Found something you love?",
    "Simply capture it, search it, and discover pieces that speak to your style.",
    "Save your favorite brands. Explore new ones. Build your own personal fashion mall.",
    "No endless scrolling.",
    "No advertising deciding what you should wear.",
    "We use technology for you, not against you.",
    "Intelligence that understands your taste, without putting it in a box.",
    "Just intelligent discovery, driven by your intent.",
    "Because fashion isn't about finding what everyone else is wearing.",
    "It's about discovering what makes you, you.",
    "DECRU.",
    "Fashion, found. Not fed.",
]
# cue name -> (line number, word index within that line)
CUES = {
    'endless': (2, 3), 'experience': (5, 4), 'world': (6, 6),
    'same': (1, 7), 'everyone': (1, 9), 'discovering': (2, 12), 'following': (2, 15),
    'personal': (3, 6), 'expressive': (3, 8), 'moreYou': (3, 9), 'decru1': (4, 1),
    'taste': (6, 10), 'style': (6, 12), 'where': (6, 14), 'capture': (8, 1), 'search': (8, 3), 'discover': (8, 6),
    'explore': (9, 4), 'build': (9, 7), 'mall': (9, 12), 'advertising': (11, 1), 'forYou': (12, 3), 'notAgainst': (12, 5),
    'box': (13, 10), 'intent': (14, 6), 'wearing': (15, 9), 'you2': (16, 3), 'decru2': (17, 0), 'found': (18, 1), 'notFed': (18, 2),
}
norm = lambda w: re.sub(r'[^a-z]', '', w.lower().replace('deh-kroo', 'decru'))


def main(take='A'):
    words, inside = [], False   # drop the delivery tags, e.g. "[reflective, warm, intimate]"
    for w in json.load(open(HERE / f'vo/words_{take}.json'))['words']:
        if w['type'] != 'word': continue
        if w['text'].startswith('['): inside = True
        if not inside: words.append(w)
        if w['text'].endswith(']'): inside = False
    spoken = [norm(w['text']) for w in words]
    script = [norm(w) for line in LINES for w in line.split()]
    if spoken != script:   # every word of the official script, in order, nothing added
        bad = next(i for i, (a, b) in enumerate(zip(spoken + [''] * 9, script + [''] * 9)) if a != b)
        sys.exit(f'take {take} does not match the script at word {bad}: {spoken[bad:bad+5]} vs {script[bad:bad+5]}')
    tl = json.load(open(HERE / 'timeline.json'))
    lines, i = {}, 0
    for n, text in enumerate(LINES, 1):
        k = len(text.split()); ws = words[i:i + k]; i += k
        lines[f'l{n}'] = {'t0': round(ws[0]['start'] + OFFSET, 3), 't1': round(ws[-1]['end'] + OFFSET, 3), 'text': text, '_w': ws}
    cues = {c: round(lines[f'l{n}']['_w'][j]['start'] + OFFSET, 3) for c, (n, j) in CUES.items()}
    for l in lines.values(): l.pop('_w')
    tl.update({'duration': round(lines['l18']['t1'] + TAIL, 2), 'lines': lines, 'words': cues,
               'vo': {'take': f'audio/raw/vo{take}.mp3', 'offset': OFFSET}})
    tl.pop('provisional', None)
    json.dump(tl, open(HERE / 'timeline.json', 'w'), indent=1)
    print(f'take {take}: {len(spoken)} words match the script; voice {lines["l1"]["t0"]}–{lines["l18"]["t1"]} s; film {tl["duration"]} s')


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'A')
