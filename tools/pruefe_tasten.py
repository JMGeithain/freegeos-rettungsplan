#!/usr/bin/env python3
"""Prueft die unterstrichenen Buchstaben (Tastenkuerzel) der Menues.

GOC zaehlt ihre Stelle im Quelltext: Eine Umschreibung wie \\237 fuer ue
gilt als vier Zeichen. Steht der Buchstabe dahinter, wird die falsche
Stelle unterstrichen, und am Textende stuerzt die Fehlerpruef-Fassung ab.
Darum muss der Buchstabe vor dem ersten Umlaut stehen.
Aufruf:  python3 pruefe_tasten.py"""
import glob
import os
import re
import sys

here = os.path.dirname(os.path.abspath(__file__))
bad = 0
for f in sorted(glob.glob(os.path.join(here, '..', 'Rettungsplan', '*.go[ch]'))):
    for n, line in enumerate(open(f), 1):
        for key, text in re.findall(r"GI_visMoniker = '(.)', \"([^\"]*)\"", line):
            pos = text.find(key)
            esc = text.find('\\')
            if pos < 0 or (0 <= esc < pos):
                print('%s:%d: \'%s\' in "%s"' % (os.path.basename(f), n, key, text))
                bad += 1
sys.exit(bad != 0)
