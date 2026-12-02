# Vision battery for Chai Caafi sweep shots (ortaya/pmm lineage 2026-12-02).
# Scale-1 copies analyzed via OpenRouter google/gemini-3-flash-preview (gemini-2.5-flash retired 12-01),
# threaded 5-wide, machine verdict line, reasoning tokens guarded (max_tokens 1800 + effort low).
import base64, json, os, subprocess, urllib.request
from concurrent.futures import ThreadPoolExecutor

V2 = "/Users/rleon/sites/chai-caafi/shots/v2"
S1 = "/Users/rleon/sites/chai-caafi/shots/s1"
os.makedirs(S1, exist_ok=True)

PAGES = ["index", "menu", "chai-coffee-ashburn", "bites-ashburn", "baithak-ashburn", "contact", "privacy", "thanks"]
SHOTS = [(p, vp) for p in PAGES for vp in ("desktop", "mobile")]

key = None
for line in open(os.path.expanduser("~/.hermes/.env")):
    if line.startswith("OPENROUTER_API_KEY="):
        key = line.split("=", 1)[1].strip().strip('"').strip("'")
assert key, "no OPENROUTER_API_KEY"

def scale(p, vp):
    src = os.path.join(V2, f"{p}_{vp}.png")
    dst = os.path.join(S1, f"{p}_{vp}.png")
    w = "1265" if vp == "desktop" else "390"
    subprocess.run(["sips", "--resampleWidth", w, src, "--out", dst], capture_output=True, check=True)
    return dst

GUARD = ("Do NOT flag (they are by-design or capture artifacts, not defects): "
         "faint circles/steam strokes clearly BEHIND text; rotated tape/ribbon-style tags overlapping card edges (intentional); "
         "dashed rules with uneven end dashes; ordinary responsive line-wrapping in the footer; 1-2px alignment nits; "
         "low-contrast IMPRESSIONS on the dark espresso palette (footline #bfae9c on #241c15 is ~7:1); "
         "blank/blocked third-party Google Maps tiles inside the map band (say MAP-BLANK instead); "
         "filled vs ghost buttons differing in width because their label text differs; "
         "sparse tick/ruler ornaments ending short of the right edge; "
         "generous alternating whitespace between page sections (site rhythm).")
Q = ("This is a full-page {vp} ({w}px wide) screenshot of a small cafe business website (South Asian chai + coffee shop). "
     "List every REAL visual or layout defect: misaligned columns/grids, text overflowing or clipped, overlapping elements "
     "that are clearly unintentional, stretched or cropped images, broken nav or footer, garbled characters, stray emoji in "
     "headings/logo. {guard} Answer in 1-3 short lines, then end with EXACTLY one line: "
     "\"VERDICT: CLEAN\" or \"VERDICT: MAP-BLANK\" or \"VERDICT: DEFECTS\".")

def ask(path, p, vp):
    b = base64.b64encode(open(path, "rb").read()).decode()
    body = {
        "model": "google/gemini-3-flash-preview",
        "max_tokens": 1800,
        "reasoning": {"effort": "low"},
        "messages": [{"role": "user", "content": [
            {"type": "image_url", "image_url": {"url": f"data:image/png;base64,{b}"}},
            {"type": "text", "text": Q.format(vp=vp, w=("1265" if vp == "desktop" else "390"), guard=GUARD)},
        ]}],
    }
    req = urllib.request.Request(
        "https://openrouter.ai/api/v1/chat/completions",
        data=json.dumps(body).encode(),
        headers={"Content-Type": "application/json", "Authorization": f"Bearer {key}",
                 "HTTP-Referer": "https://onsmalltalk.com", "X-Title": "websites-lane-sweep"},
    )
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=90) as r:
                j = json.load(r)
        except Exception as e:
            if attempt == 2:
                return {"verdict": "ERROR", "detail": str(e)[:200]}
            continue
        ch = j.get("choices", [{}])[0]
        txt = (ch.get("message") or {}).get("content")
        if not txt:  # content=null reasoning-token trap (field lesson 12-01)
            if attempt == 2:
                return {"verdict": "ERROR", "detail": f"content null, finish={ch.get('finish_reason')}"}
            continue
        txt = txt.strip()
        v = "DEFECTS"
        for cand in ("CLEAN", "MAP-BLANK", "DEFECTS"):
            if f"VERDICT: {cand}" in txt:
                v = cand
                break
        return {"verdict": v, "detail": txt[:400]}

paths = {}
with ThreadPoolExecutor(4) as ex:
    for (p, vp), path in zip(SHOTS, ex.map(lambda t: scale(*t), SHOTS)):
        paths[f"{p}-{vp}"] = path
results = {}
with ThreadPoolExecutor(5) as ex:
    futs = {ex.submit(ask, paths[k], k.split("-")[0] if not k.startswith("chai-coffee") and not k.startswith("bites-") and not k.startswith("baithak-") else "-".join(k.split("-")[:-1]), k.split("-")[-1]): k for k in paths}
    for f, k in futs.items():
        results[k] = f.result()
        print(k, results[k]["verdict"])
json.dump(results, open("/Users/rleon/sites/chai-caafi/shots/vision-results.json", "w"), indent=1)
n_def = sum(1 for v in results.values() if v["verdict"] in ("DEFECTS", "ERROR"))
print("DONE | shots", len(results), "| defects+errors", n_def)
