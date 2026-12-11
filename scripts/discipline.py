"""Which riding discipline(s) a deal belongs to: road, gravel, mountain.

Used by deal_finder.py to fill each deal's `disc` list, which the Road,
Gravel and Mountain hub pages use for their own deals strip.

Rules, in order:
1. A discipline word in the title ("Road", "Gravel", "MTB", "Mountain",
   "Cyclocross") is taken at its word.
2. Otherwise model names and component families decide (Tarmac -> road,
   Crux -> gravel, Lyrik -> mountain, XPLR -> gravel, T-Type -> mountain...).
3. Tire sizes: 700c up to 32mm road, 33-55mm gravel; 29/27.5" in inches
   mountain (2.1-2.25" also gravel, since people run those on drop-bar bikes).
4. Anything that fits every bike (tools, lube, Garmin, lights, bottle cages)
   gets no discipline: it stays on the main deals page only.

A deal can have more than one discipline. Run this file to see how the current
data/deals.json gets sorted.
"""
from __future__ import annotations

import re

ROAD, GRAVEL, MTB = "road", "gravel", "mountain"
ORDER = (ROAD, GRAVEL, MTB)

# 1. Explicit discipline words
EXPLICIT = [
    (GRAVEL, re.compile(r"\bgravel\b|\bcyclo-?cross\b|\bcx\b|\ball-?road\b|\badventure\b", re.I)),
    (ROAD, re.compile(r"\broad\b|\baero\b|\btriathlon\b|\btime ?trial\b|\btt bike\b|\bcriterium\b", re.I)),
    (MTB, re.compile(r"\bmtb\b|\bmountain\b|\be-?mtb\b|\benduro\b|\bdownhill\b|\bdh\b|\bfreeride\b|"
                     r"\btrail bike\b|\bdowncountry\b|\bxc\b", re.I)),
]

# 2a. Bike and frame model names (only checked for bikes and framesets, since
#     several are ordinary words: Epic, Status, Ultimate, Spark, Reign...)
BIKE_MODELS = [
    (GRAVEL, r"crux|diverge|grail|grizl|checkpoint|aspero|topstone|kaius|kanzo|exploro|revolt|"
             r"stigmata|super ?x|superx|terra|warbird|tru?e north|gs1|gvr|melee|open u\.?p|open mind|"
             r"wilier rave|rave slr|g-?ses|addict gravel|urs|rouvida|diverge str|creo|"
             r"cutthroat|fezzari shafer|allied able|echo|sequoia|checkmate|frontier"),
    (ROAD, r"tarmac|aethos|roubaix|allez|supersix|super six|caad|synapse|systemsix|aeroad|"
           r"ultimate|endurace|speedmax|emonda|madone|domane|teammachine|timemachine|"
           r"roadmachine|dogma|prince|f[- ]?series|addict(?! gravel)|foil|ostro|o2 vam|"
           r"factor one|venge|propel|tcr|defy|\br5\b|\bs5\b|\bcaledonia\b|\bsoloist\b|"
           r"orca|zeit|zeitgeist|rhombus|tdf|bianchi oltre|oltre|specialissima|"
           r"\b725\b|\b795\b|blade|aria|\balto\b|allied alfa|helium|fr-?\d|"
           r"ventum one|ventum ns1|falcn|noah|fenix"),
    (MTB, r"stumpjumper|stumpy|epic|levo|kenevo|enduro|chisel|status|fuse|demo|spark|"
          r"genius|ransom|scale|habit|scalpel|jekyll|trigger|moterra|trance|reign|"
          r"anthem|xtc|hightower|tallboy|bronson|megatower|nomad|5010|heckler|vala|"
          r"blur|v10|sb\d{3}|arc|ripmo|ripley|ripley af|switchblade|mach 4|trail 429|"
          r"firebird|shadowcat|shuttle|occam|rallon|oiz|alma|\brise\b|\bwild\b|"
          r"top fuel|fuel ex|slash|supercaliber|procaliber|marlin|roscoe|session|"
          r"spectral|neuron|exceed|lux|strive|stoic|torque|sight|optic|range|"
          r"tyee|hugene|instinct|spire|rocky|sentinel|rascal|smuggler|ripsaw|"
          r"druid|pole|meta|zesty|thunder|banshee|titan|bc40|bc\d0|mondraker|"
          r"fourstroke|lumen|foxy|crafty|dune|raze|summum|jeffsy|capra|tues|capra|caliber"),
]
BIKE_MODELS = [(d, re.compile(rf"\b(?:{p})\b", re.I)) for d, p in BIKE_MODELS]

# 2b. Component families (checked for every category)
PARTS = [
    (GRAVEL, r"xplr|grx|ekar|campagnolo ekar|303 xplr|g23|g27|g ?ses|terra speed|terra trail|"
             r"pathfinder|tracer|g-?one|rambler|riddler|ramblers?|gravelking|gravel ?king|"
             r"cinturato gravel|cinturato h|cinturato m|vittoria terreno|terreno|"
             r"rekon race(?=.*\b(?:700|40c|45c|50c)\b)|receptor|reaver|"
             r"rapide clx ii|terra clx|roval terra|lauf|grit|rudy|redshift|shockstop|"
             r"future ?shock|kitchen ?sink|cowchipper|woodchipper|coefficient rr|"
             r"nemesis|ritchey venturemax|venturemax|crest|gr\d{3,4}|enve ses ar|"
             r"roval terra|x ?-?lab gravel|garbaruk|solix g|\bgrc\b|\bgr ?1[68]00\b"),
    (ROAD, r"dura-?ace|ultegra|\b105\b|r9[12]\d0|r81\d0|r71\d0|\bred axs\b|\bred etap\b|"
           r"force axs(?!.*xplr)|force etap(?!.*xplr)|rival axs(?!.*xplr)|super record|record|"
           r"chorus|centaur|potenza|"
           r"gp ?5000|gp5k|grand prix|pro one|power cup|p ?zero|corsa|turbo cotton|"
           r"s-?works turbo|rapidair|cinturato velo|tufo|veloflex|pro6|aerothan road|"
           r"rapide|alpinist|\bclx\b|\b(?:202|262|303|353|404|454|808|858)(?! xplr)\b(?=.*(?:nsw|firecrest|"
           r"\bs\b|sw|road|tubeless|wheel))|ses ?\d\.\d|arc 1100|erc 1100|arc 1400|erc 1400|"
           r"pr 1400|princeton|hed vanquish|reynolds|aerocoach|"
           r"vision metron|metron|aerus|tavelo|rapide|\bsl8\b|\bsl9\b|"
           r"road shoes?|look keo|\bkeo\b|speedplay|dura-?ace pedal|ultegra pedal|"
           r"\btt\b|aero bar|vuka|clip-?ons?|base ?bar"),
    (MTB, r"\beagle\b|t-?type|transmission(?!.*road)|\bxtr\b|\bxt\b|\bslx\b|\bdeore\b|"
          r"m9[12]\d0|m8[12]\d0|m7[12]\d0|m6[12]\d0|\bgx\b|\bnx\b|\bsx\b|\bx0\b|\bxx\b|"
          r"\bxx sl\b|\bxx1\b|\bx01\b|\b1987\b|"
          r"boost(?!.*saddle)|super ?boost|29er|29(?:\"|”|in)|27\.5(?:\"|”|in)?|650b|"
          r"\bfox (?:32|34|36|38|40)\b|\b(?:32|34|36|38|40) (?:factory|performance|rhythm|"
          r"float|grip)|float x2?|\bdhx2?\b|\bdpx2\b|float dps|live valve|"
          r"pike|lyrik|zeb|\bsid\b|\bsid sl\b|reba|recon|judy|psylo|domain|yari|boxxer|"
          r"super deluxe|\bdeluxe\b|vivid|monarch|\bmarzocchi\b|bomber|ohlins|"
          r"\bdvo\b|\bext\b|cane creek (?:kitsuma|helm|db)|helm|kitsuma|\bdb ?air\b|"
          r"\bcode\b|\bmaven\b|\bguide\b|\blevel\b|\bdb8\b|saint|zee|\bm[4-9]1\d0\b|"
          r"\b4-?piston\b|hayes dominion|dominion|trickstuff|magura mt|\bmt[5-8]\b|"
          r"minion|assegai|dissector|rekon(?! race)|aggressor|high ?roller|dhr|dhf|"
          r"ardent|forekaster|ikon|aspen|shorty|wetscream|"
          r"magic mary|nobby nic|hans dampf|racing ralph|racing ray|wicked will|"
          r"big betty|tacky chan|albert|eddy current|"
          r"butcher|purgatory|eliminator|ground control|fast trak|"
          r"hellkat|regolith|nevegal|vigilante|trail boss|verdict|judge|"
          r"martello|mazza|agarro|barzo|mezcal|"
          r"dropper|oneup v3|transfer|reverb|bikeyoke|revive|9point8|fall line|"
          r"pnw|rainier|loam|coast|"
          r"flat pedals?|platform pedal|\bstamp\b|\bmallet\b|chester|atlas pedal|"
          r"(?<!handl)e-?bar|riser bar|\brise\b(?=.*bar)|35mm (?:bar|stem|clamp)|\b35 ?mm\b|"
          r"lock-?on grips?|\bgrips?\b|chainguide|chain guide|bash ?guard|"
          r"tire inserts?|cushcore|rimpact|tannus|huck norris|edc|"
          r"turbo levo|levo|kenevo|avinox|bosch cx|cx gen|ep8|ep801|e-?mtb|"
          r"i9 hydra|hydra|industry nine 1/1|\bam30\b|\bm525\b|\bm[5-9]\d{2}\b|"
          r"traverse|control sl|roval control|xm ?\d{3,4}|ex ?\d{3,4}|fr ?\d{3,4}|"
          r"\bwtb\b|i2[5-9]|i3[0-5]|asym i|stan'?s flow|stans flow|flow mk|arch mk|"
          r"crest mk|we are one|reserve 2[5-9]|reserve 3[0-9]|"
          r"micro ?spline|xd driver(?!.*road)|\b12x148\b|\b15x110\b|\b20x110\b"),
]
# whole words only, so "helm" doesn't match "helmet" or "e-bar" "handlebar"
PARTS = [(d, re.compile(rf"(?<![a-z0-9])(?:{p})(?![a-z0-9])", re.I)) for d, p in PARTS]

# 2c. Gear that is genuinely shared between two disciplines
SHARED = [
    ({ROAD, GRAVEL}, r"industry nine ar ?\d{2}|\bi9 ar ?\d{2}|\bar ?(?:25|30|40)\b.*wheel|force axs(?!.*xplr)|rival axs(?!.*xplr)|force etap|rival etap|"
                     r"\bforce\b.*(?:crank|shifter|caliper|brake|lever)|"
                     r"\b303 (?:s|firecrest|sw)\b|\b303s\b|\bdrop ?bars?\b|flat ?mount|"
                     r"flared (?:drop )?bar|\bses 3\.4\b|\bses 4\.5\b|alpinist slt|"
                     r"look x-?track|bar tape|handlebar tape|\bsl-? ?70\b|"
                     r"road (?:&|and|/) gravel|gravel (?:&|and|/) road"),
    ({MTB, GRAVEL}, r"egg ?beater|\bcandy\b|crank ?brothers (?:candy|eggbeater|egg beater|mallet e)|"
                    r"(?<!\d )(?<!\d)\bspd\b(?!-?sl)|pd-?m(?:520|540|8100|8120|9100|9120)|xc pedals?|"
                    r"time atac|xpedo|"
                    r"\b10-5[012]t?\b|\b11-50t?\b|\b10-52t?\b|"
                    r"xc/gravel|gravel/xc|xc (?:&|and) gravel|"
                    r"recon (?:3\.0|adv)|s-works recon|\brecon (?:lace|shoe)|"
                    r"27\.2 ?mm dropper|dropper.*27\.2|transfer sl|"
                    r"\bxtr\b.*(?:rd-?m9[12]\d0|rear derailleur)|\bxt\b.*(?:rd-?m8[12]\d0|rear derailleur)"),
]
SHARED = [(ds, re.compile(rf"(?:{p})", re.I)) for ds, p in SHARED]

# Things that fit every bike: leave them on the main deals page only
UNIVERSAL = re.compile(r"\bgarmin\b(?!.*pedal)|\bwahoo\b(?!.*(?:speedplay|pedal))|hammerhead|"
                       r"\bvaria\b|\bradar\b|\blights?\b|lumens?|\bpumps?\b|floor pump|"
                       r"\blube\b|\bwax\b|degreaser|cleaner|sealant|\bco2\b|inflator|"
                       r"bottle|cage|\bbags?\b|seat ?pack|frame ?bag|saddle ?bag|"
                       r"\btools?\b|tool kit|multi-?tool|repair stand|work ?stand|torque|"
                       r"\bwrench|pliers|\bchain checker|bearing press|"
                       r"\blocks?\b|\bracks?\b|\bhitch\b|car rack|kickstand|fenders?|"
                       r"\bsocks?\b|\bgloves?\b|sunglasses|eyewear|\bcap\b|\bbeanie\b|"
                       r"\btubes?\b|valve|tpu tube|tubolito|aerothan(?! road)|"
                       r"bar end plugs?|end plugs?|top cap|decal|"
                       r"heart rate|hrm|\bsensor\b|trainer|kickr|zwift", re.I)

TIRE_MM = re.compile(r"700\s*[x×]\s*(\d{2})\s*c?|(?<![\d.])(\d{2})\s*c\b|(\d{2})\s*mm\b(?=.*tire)|"
                     r"(\d{2})-622", re.I)
TIRE_IN = re.compile(r"(?:29|27\.5|26)\s*(?:\"|in|”)?\s*[x×]\s*(\d\.\d{1,2})", re.I)


def tire_size(text: str) -> set[str]:
    out = set()
    m = TIRE_IN.search(text)
    if m:
        w = float(m.group(1))
        out.add(MTB)
        if w <= 2.25:
            out.add(GRAVEL)
        return out
    for m in TIRE_MM.finditer(text):
        mm = int(next(g for g in m.groups() if g))
        if 20 <= mm <= 32:
            out.add(ROAD)
        elif 33 <= mm <= 55:
            out.add(GRAVEL)
    return out


def classify(title: str, category: str = "", variant: str = "", product_type: str = "") -> list[str]:
    """Disciplines for one deal, in road/gravel/mountain order ([] = fits any bike)."""
    text = f"{title} {product_type}"
    hits = {d for d, rx in EXPLICIT if rx.search(text)}
    # XPLR / GRX always mean gravel, even next to "Road" or on a road frame
    # (an R5 with RED XPLR is road + gravel)
    xplr = bool(re.search(r"\bxplr\b|\bgrx\b", text, re.I))
    if hits:
        return [d for d in ORDER if d in hits | ({GRAVEL} if xplr else set())]

    if category in ("bikes", "framesets"):
        hits |= {d for d, rx in BIKE_MODELS if rx.search(title)}
    shared = set()
    for ds, rx in SHARED:
        if rx.search(text):
            shared |= ds
    hits |= {d for d, rx in PARTS if rx.search(text)}
    if category in ("tires", "wheels") or re.search(r"\btires?\b|\bwheel", text, re.I):
        hits |= tire_size(f"{title} {variant}")
    # Shimano road groups (Dura-Ace, Ultegra, 105) stay road-only: Shimano's
    # gravel group is GRX. Mountain wins over road when both match by accident
    # (e.g. "XD driver" + "Eagle").
    if MTB in hits and ROAD in hits and GRAVEL not in hits and not shared:
        hits.discard(ROAD)
    hits |= shared
    if xplr:
        hits.add(GRAVEL)
    # tools, lube, computers, lights, bottle cages... fit any bike, unless a
    # discipline-specific part name matched too (e.g. "Eagle chain", "XPLR cage")
    if not (hits - tire_size(f"{title} {variant}")) and UNIVERSAL.search(text):
        return []
    return [d for d in ORDER if d in hits]


if __name__ == "__main__":       # report on the current data/deals.json
    import json
    import pathlib
    import sys
    from collections import Counter
    path = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else
                        pathlib.Path(__file__).resolve().parent.parent / "data" / "deals.json")
    data = json.loads(path.read_text())
    tot = Counter()
    for c in data["categories"]:
        cnt = Counter()
        for it in c["items"]:
            ds = classify(it["title"], it["category"], it.get("variant", ""))
            for d in ds or ["none"]:
                cnt[d] += 1
            tot.update(ds or ["none"])
        print(f"{c['key']:12} {len(c['items']):4}  " +
              "  ".join(f"{d}={cnt[d]}" for d in (*ORDER, "none")))
    print("total        " + "  ".join(f"{d}={tot[d]}" for d in (*ORDER, "none")))
    if "-v" in sys.argv:
        for c in data["categories"]:
            for it in c["items"]:
                print(f"{','.join(classify(it['title'], it['category'], it.get('variant', ''))) or '-':22}"
                      f" [{c['key']}] {it['title'][:90]}")
