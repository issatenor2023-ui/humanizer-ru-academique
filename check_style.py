#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Contrôle de style et d'intégrité pour un texte russe académique.
Usage: python3 check_style.py fichier.docx [fichier_apres.docx]
"""
import sys, re, zipfile, statistics

BAN = ["является","представляет собой","носит характер","однако","при этом",
       "таким образом","в связи с этим","в свою очередь","ключев","критически важно",
       "немаловажно","играет важную роль","в целях","в рамках","в контексте",
       "осуществля","обеспечива","данн"]

def text_of(path):
    if path.lower().endswith(".docx"):
        with zipfile.ZipFile(path) as z:
            xml = z.read("word/document.xml").decode("utf-8","ignore")
        xml = re.sub(r"<w:footnoteReference[^>]*/>", " REF ", xml)
        parts = re.findall(r"<w:t[^>]*>(.*?)</w:t>", xml, re.S)
        txt = "".join(parts)
        for a,b in (("&amp;","&"),("&lt;","<"),("&gt;",">"),("&quot;",'"')):
            txt = txt.replace(a,b)
        return txt
    return open(path, encoding="utf-8").read()

def sentences(txt):
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+", txt) if s.strip()]

def report(txt):
    s = sentences(txt)
    lens = [len(x.split()) for x in s] or [0]
    words = len(txt.split())
    long_ = sum(1 for n in lens if n >= 25)
    short = sum(1 for n in lens if n <= 6)
    print("mots: %d | phrases: %d | moyenne: %.1f | 25+ mots: %d (%.0f%%) | 6- mots: %d (%.0f%%)" % (
        words, len(s), statistics.mean(lens), long_, 100*long_/len(s), short, 100*short/len(s)))
    low = txt.lower()
    hits = [(w, low.count(w.lower())) for w in BAN]
    hits = [(w,c) for w,c in hits if c]
    print("formules repérées:", ", ".join("%s×%d" % h for h in hits) if hits else "aucune")
    print("appels de note:", len(re.findall(r"⟦\d+⟧", txt)) + txt.count(" REF "))
    print("citations «»:", len(re.findall(r"«[^»]+»", txt)))

def compare(a, b):
    nums_a = set(re.findall(r"\d+", a)); nums_b = set(re.findall(r"\d+", b))
    quotes_a = set(re.findall(r"«[^»]+»", a)); quotes_b = set(re.findall(r"«[^»]+»", b))
    notes_a = re.findall(r"⟦(\d+)⟧", a); notes_b = re.findall(r"⟦(\d+)⟧", b)
    print("\n--- comparaison ---")
    print("nombres disparus:", sorted(nums_a - nums_b) or "aucun")
    print("citations disparues:", len(quotes_a - quotes_b))
    if notes_a or notes_b:
        print("notes avant/après: %d/%d | manquantes: %s" % (
            len(notes_a), len(notes_b), sorted(set(notes_a) - set(notes_b)) or "aucune"))

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__); sys.exit(1)
    a = text_of(sys.argv[1]); report(a)
    if len(sys.argv) > 2:
        b = text_of(sys.argv[2]); report(b); compare(a, b)
