"""Sleep Tracker - log sleep, see averages and quality tips.
Stdlib only. Run: python3 sleep_tracker.py [--demo]
"""
import sys, json, os
DATA = "sleep_log.json"

def load():
    if os.path.exists(DATA):
        try:
            with open(DATA) as f: return json.load(f)
        except Exception: pass
    return []

def save(d):
    with open(DATA, "w") as f: json.dump(d, f, indent=2)

def quality(hours):
    if hours >= 9: return "Excellent 😴 (long sleep)"
    if hours >= 7: return "Good ✅ (7-9h is ideal for most people)"
    if hours >= 6: return "Fair — try to get 7+ hours"
    return "Poor ⚠️ — you need more sleep"

def summary(log):
    if not log: print("No sleep logged yet."); return
    hrs = [e["hours"] for e in log]
    avg = sum(hrs) / len(hrs)
    print(f"\n😴 Nights logged: {len(log)} | Average: {avg:.1f}h | Best: {max(hrs):.1f}h | Worst: {min(hrs):.1f}h")
    print(f"Last night: {hrs[-1]:.1f}h — {quality(hrs[-1])}")
    if avg < 7: print("Tip: keep a fixed bedtime, avoid screens 1h before bed.")
    elif avg > 9: print("Tip: very long sleep can mean poor quality — keep a regular schedule.")

def demo():
    log = [{"date": "2026-12-05", "hours": 7.5}, {"date": "2026-12-06", "hours": 6.5}, {"date": "2026-12-07", "hours": 8.0}]
    save(log); summary(log)
    print("Demo: logged 3 nights (7.5h, 6.5h, 8.0h)")

def main():
    if "--demo" in sys.argv:
        demo(); return
    log = load()
    while True:
        summary(log)
        print("\n1. Log last night's sleep  2. View all  3. Exit")
        c = input("Choose: ").strip()
        if c == "1":
            try:
                h = float(input("Hours slept (e.g. 7.5): "))
                if not 0 < h <= 24: raise ValueError
                date = input("Date (YYYY-MM-DD, blank=today): ").strip() or "today"
                log.append({"date": date, "hours": h}); save(log)
                print(f"Logged {h}h — {quality(h)}")
            except ValueError: print("Enter hours between 0 and 24.")
        elif c == "2":
            for e in log: print(f"  {e['date']}: {e['hours']}h")
        elif c == "3": break
        else: print("Choose 1-3.")

if __name__ == "__main__":
    main()
