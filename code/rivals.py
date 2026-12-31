"""The rivals, locked with the throw: an ordinary computer's throw, a stopped clock, and the AI's own forecast.
The AI's forecast was written on 31 December 2026 for all 300 questions, before the pick and the throw, from the same histories
the bands come from. No market prices and no published forecasts were used."""
import json, os, secrets, sys
from bands import HERE
CLOCK = 8
AI = {  # band the AI expects, by series: 8 or 9 means "about as usual"
"brent":6,"usgas":8,"mood":8,"arxiv":8,"biorxiv":9,"gistemp":7,"cet":10,"ewp":8,"wikizim":6,"enwiki":8,"quakes":7,"mead":8,"sunspots":7,
"kariba":9,"bitcoin":8,"vix":8,"asteroids":8,"cocoa":7,"coffee":7,"maize":9,"copper":9,"rice":9,"tea":8,"sugar":8,"uranium":10,"rand":8,
"yen":8,"pound":9,"rupee":11,"real":7,"bananas":9,"eggs":9,"coffeelb":7,"power":12}
def ai(q):
    if q["series"] != "event": return AI[q["series"]]
    t = q["question"]
    for word, b in (("Marathon", 7), ("Antarctica", 7), ("Arctic sea ice this winter", 6), ("Arctic sea ice this summer", 7), ("Tour de France", 13),
                    ("Rockets", 9), ("Atlantic", 7), ("Super Bowl", 8), ("strongest earthquake", 6), ("central England", 11), ("whole Earth", 9), ("Nenana", 8)):
        if word in t: return b
    return 8
if __name__ == "__main__":
    pool = json.load(open(HERE + "/../pool/pool.json")); L = os.path.join(HERE, "../locked/")
    json.dump({str(q["id"]): ai(q) for q in pool}, open(L + "ai_forecast.json", "w"), separators=(",", ":"))
    name = L + ("control_throw.json" if "--real" in sys.argv else "rehearsal_control.json")
    if "--real" in sys.argv and os.path.exists(name): raise SystemExit("Already thrown.")
    json.dump([1 + secrets.randbelow(16) for _ in range(100)], open(name, "w")); print("locked", name)
