"""Turns a fall into its answer. The answer is always the band, as a plain range. prompt.md tells the AI how to add the one line of reading."""
import hashlib, json
from bands import NAMES, HERE
def show(v, unit, dec=None):
    if unit == "h:mm:ss": return f"{v//3600}:{v%3600//60:02d}:{v%60:02d}"
    return f"{v:,.{0 if isinstance(v, int) else dec or 1}f}"
def answer(q, band):
    c, u = q["cuts"], q["unit"].split(",")[0]; pre = ""
    if u.startswith("US$"): pre, u = "US$", u[3:].strip()
    tail = "" if u in ("h:mm:ss", "", "magnitude") else " " + u; dec = max(len(repr(x).split(".")[1]) if "." in repr(x) else 0 for x in c); f = lambda v: pre + show(v, u, dec)
    if band == 1: return f"{f(c[0])}{tail} or less"
    if band == 16: return f"More than {f(c[14])}{tail}"
    return f"More than {f(c[band-2])}, up to {f(c[band-1])}{tail}"
def decoy(value, qid, band):
    """Another fall for the same question, never scored. If its reading suits the outcome just as well, the reading was only words."""
    d = 1 + int(hashlib.sha256(f"decoy|{value}|{qid}".encode()).hexdigest(), 16) % 15
    return d + (d >= band)
