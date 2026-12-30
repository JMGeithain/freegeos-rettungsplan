#!/usr/bin/env python3
"""Erzeugt die englische Ausgabe "Escape Plan" (Ordner EscapePlan).

Es gibt nur einen Quelltext, den deutschen in Rettungsplan/. Dieses Skript
kopiert ihn und setzt dabei die Texte aus englisch/texte.txt ein. Fehlt ein
Text oder hat sich der deutsche geaendert, bricht es mit einer Meldung ab;
so kann die englische Ausgabe nicht unbemerkt veralten.

Aufruf:  python3 tools/make_englisch.py

Aufbau von englisch/texte.txt, je Text ein Block:
    [Name]          Objekt oder Chunk; [Objekt.FELD] fuer andere Felder
    de: Wand        deutscher Text, nur zur Kontrolle
    en: W|Wall      Buchstabe der Tastenwahl, Strich, englischer Text
Bei Listen (Text enthaelt |) steht jeder Eintrag in einer eigenen Zeile.
Geschrieben wird wie in GOC: \\r = Zeilenende, \\237 = ue im GEOS-Zeichensatz."""
import os
import re
import shutil
import sys

root = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
SRC = os.path.join(root, 'Rettungsplan')
DST = os.path.join(root, 'EscapePlan')
TABLE = os.path.join(root, 'englisch', 'texte.txt')

LIT = r'"(?:[^"\\]|\\.)*"'
FIELDS = ('GDCI_noNameText|GDCI_templateDir|GDGI_untitledName|'
          'ATTR_GEN_INIT_FILE_CATEGORY|ATTR_GEN_HELP_FILE')

# Stellen ausserhalb der Textobjekte: Datei, alt, neu, wie oft
CODE = [
    ('gmath.goh', "*textEnd++ = ',';", "*textEnd++ = '.';", 2),              # 3.45 m
    ('gtool.goh', 'textEnd = AppendText(textEnd, ",");', 'textEnd = AppendText(textEnd, ".");', 1),  # 17.5 cm
    ('gtool.goh', '" qm"', '" sq m"', 1),
    # Datum 2026-12-22 (ISO 8601): eindeutig fuer Briten und Amerikaner
    ('gcmd.goh', 'textEnd = AppendText(textEnd, ".");', 'textEnd = AppendText(textEnd, "-");', 2),
    ('gcmd.goh', 'textEnd = AppendNumber(textBuffer, now.TDAT_day, 2);', 'textEnd = AppendNumber(textBuffer, now.TDAT_year, 4);', 1),
    ('gcmd.goh', 'AppendNumber(textEnd, now.TDAT_year, 4);', 'AppendNumber(textEnd, now.TDAT_day, 2);', 1),
    ('rettpl.goc', 'DATEI:     rettpl.goc', 'DATEI:     escpl.goc', 1),
    ('rettpl.gp', 'DATEI:     rettpl.gp', 'DATEI:     escpl.gp', 1),
    ('rettpl.gp', 'name     rettpl.app', 'name     escpl.app', 1),
    ('rettpl.gp', 'longname "Rettungsplan"', 'longname "Escape Plan"', 1),
    ('local.mk', 'GEODE = rettpl', 'GEODE = escpl', 1),
]
# so heissen die Dateien der englischen Ausgabe
RENAME = {'rettpl.goc': 'escpl.goc', 'rettpl.gp': 'escpl.gp'}


def fail(text):
    sys.exit('make_englisch: ' + text)


def mask(s):
    """Kommentare durch Leerzeichen ersetzen, Stellen bleiben gleich."""
    return re.sub(r'%s|/\*.*?\*/' % LIT,
                  lambda m: m.group() if m.group()[0] == '"' else re.sub(r'[^\n]', ' ', m.group()),
                  s, flags=re.S)


def join(lits):
    return ''.join(x[1:-1] for x in re.findall(LIT, lits))


def neutral(t):
    """Masse und Zahlen brauchen keine Uebersetzung."""
    return re.fullmatch(r'[\d,:. ]*(cm|m)?|OK', t)


def extract(s):
    """Alle Texte einer Datei: (Name, Anfang, Ende, Taste, Text, Art)"""
    m = mask(s)
    out, name = [], None
    pat = re.compile(
        r'@object\s+\w+\s+(?P<obj>\w+)'
        r'|@chunk\s+char\s+(?P<chunk>\w+)\[\]\s*=\s*(?P<clit>(?:%s\s*)+);'
        r'|@visMoniker\s+(?P<mon>\w+)\s*=\s*(?P<mlit>%s)'
        r"|GI_visMoniker\s*=\s*(?P<vlit>(?:'(?P<key>.)',\s*)?%s)"
        r'|(?P<field>%s)\s*=\s*(?P<flit>%s)' % (LIT, LIT, LIT, FIELDS, LIT))
    for x in pat.finditer(m):
        if x.group('obj'):
            name = x.group('obj')
        elif x.group('chunk'):
            out.append((x.group('chunk'),) + x.span('clit') + (None, join(x.group('clit')), 'chunk'))
        elif x.group('mon'):
            out.append((x.group('mon'),) + x.span('mlit') + (None, join(x.group('mlit')), 'mon'))
        elif x.group('vlit'):
            lit = re.search(LIT + r'$', x.group('vlit')).group()
            out.append((name,) + x.span('vlit') + (x.group('key'), join(lit), 'mon'))
        else:
            out.append((name + '.' + x.group('field'),) + x.span('flit') +
                       (None, join(x.group('flit')), 'field'))
    return out


def read_table():
    table, name = {}, None
    for n, line in enumerate(open(TABLE, encoding='utf-8'), 1):
        line = line.rstrip('\n')
        if not line or line.startswith('#'):
            continue
        if line.startswith('['):
            name = line[1:-1]
            if name in table:
                fail('texte.txt:%d: [%s] steht zweimal da' % (n, name))
            table[name] = {'de': [], 'en': []}
        elif line[:4] in ('de: ', 'en: '):
            table[name][line[:2]].append(line[4:])
        else:
            fail('texte.txt:%d: unverstaendliche Zeile' % n)
    return table


def main():
    table = read_table()
    used = set()
    result, keys = {}, {}
    comps, closed = {}, set()
    for f in sorted(os.listdir(SRC)):
        s = open(os.path.join(SRC, f), encoding='ascii').read()
        if f.endswith(('.goc', '.goh')):
            for x in re.finditer(r'@object\s+\w+\s+(\w+)\s*=\s*\{(.*?)\n?\}', mask(s), re.S):
                c = re.search(r'GI_comp\s*=\s*([^;]*);', x.group(2))
                if re.search(r'GIV_(POPUP|DIALOG)', x.group(2)):
                    closed.add(x.group(1))
                if c:
                    comps[x.group(1)] = re.findall(r'@(\w+)', c.group(1))
            for name, a, b, key, text, kind in reversed(extract(s)):
                if neutral(text) and name not in table:
                    s = s[:a] + s[a:b].replace(',', '.') + s[b:] if not key else s
                    continue
                if name not in table:
                    fail('%s: [%s] "%s" fehlt in texte.txt' % (f, name, text))
                t = table[name]
                used.add(name)
                de = '|'.join(t['de'])
                if de != (key + '|' if key else '') + text:
                    fail('[%s]: deutscher Text geaendert, bitte uebersetzen:\n  %s\n  %s'
                         % (name, de, text))
                en = t['en']
                if len(en) != len(t['de']):
                    fail('[%s]: %d statt %d Eintraege' % (name, len(en), len(t['de'])))
                if key:
                    k, e = en[0].split('|', 1)
                    if len(k) != 1 or k not in e:
                        fail("[%s]: '%s' kommt in \"%s\" nicht vor" % (name, k, e))
                    keys[name] = k.lower()
                    new = "'%s', \"%s\"" % (k, e)
                elif kind == 'chunk' and len(en) > 1:
                    new = '\n    ' + '\n    '.join(
                        '"%s%s"' % (e, '|' if i < len(en) - 1 else '') for i, e in enumerate(en))
                else:
                    new = '"%s"' % '|'.join(en)
                s = s[:a] + new + s[b:]
        for cf, old, new, n in CODE:
            if cf == f:
                if s.count(old) != n:
                    fail('%s: "%s" steht %d-mal statt %d-mal da' % (f, old, s.count(old), n))
                s = s.replace(old, new)
        result[f] = s
    for name in table:
        if name not in used:
            fail('[%s] gibt es im Quelltext nicht mehr' % name)

    # jeder Buchstabe je Menue und Dialog nur einmal; Gruppen ohne eigenen
    # Titel gehoeren zum uebergeordneten Menue, aufklappende Menues nicht
    def flat(name):
        for c in comps.get(name, []):
            if c in keys:
                yield c
            elif c in comps and c not in closed:
                yield from flat(c)
    bad = 0
    for name in comps:
        seen = {}
        for c in flat(name):
            if keys[c] in seen:
                print("%s: '%s' doppelt: %s, %s" % (name, keys[c], seen[keys[c]], c))
                bad += 1
            seen[keys[c]] = c
    if bad:
        sys.exit(1)

    if os.path.isdir(DST):
        shutil.rmtree(DST)
    os.makedirs(DST)
    for f, s in result.items():
        if f.endswith('.goc'):
            s = ('/* ERZEUGT von tools/make_englisch.py - bitte nicht hier aendern, sondern\n'
                 ' * in Rettungsplan/ und englisch/texte.txt. */\n') + s
        with open(os.path.join(DST, RENAME.get(f, f)), 'w', encoding='ascii') as o:
            o.write(re.sub(r'[ \t]+\n', '\n', s))
    print('EscapePlan: %d Texte uebersetzt' % len(used))


if __name__ == '__main__':
    main()
