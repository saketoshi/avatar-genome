"""Can shared wording alone find the keyed option? Uses character bigrams, so no tokenizer is needed."""
import random


def grams(text):
    return {text[i:i + 2] for i in range(len(text) - 1) if not set(text[i:i + 2]) & set("。、「」 \n:")}


def leak(scenes, keys, text_pairs, rounds=5000, seed=0):
    """text_pairs: (trait, text of the high person, text of the low person).

    Guess the option whose wording is closest to the high text relative to the low text. Ties share the credit.
    Returns the hit rate, the chance rate and a one-sided p from moving the key to a random option in each scene.
    """
    credit = []
    for s in scenes:
        if s["id"] not in keys:
            continue
        options = [grams(o["title"] + "。" + o["description"]) for o in s["options"]]
        totals, n = [0.0] * len(options), 0
        for trait, high, low in text_pairs:
            if trait != s["trait"]:
                continue
            h, l = grams(high), grams(low)
            score = [(len(o & h) - len(o & l)) / max(1, len(o)) for o in options]
            best = [i for i, x in enumerate(score) if x == max(score)]
            for i in best:
                totals[i] += 1 / len(best)
            n += 1
        if n:
            credit.append(([t / n for t in totals], [o["option_id"] for o in s["options"]].index(keys[s["id"]])))
    hit = sum(c[k] for c, k in credit) / len(credit)
    rng = random.Random(seed)
    above = sum(sum(rng.choice(c) for c, _ in credit) / len(credit) >= hit - 1e-12 for _ in range(rounds))
    return {"hit": hit, "chance": sum(1 / len(c) for c, _ in credit) / len(credit), "p": (above + 1) / (rounds + 1)}


def kind_leak(scenes, keys):
    """Hit rate when each key is guessed from option kinds alone, learned from the other scenes of the same trait.

    Reports only the rate, so the author of the state rules does not learn which kinds go with which trait.
    """
    scenes = [s for s in scenes if s["id"] in keys]
    total = 0
    for s in scenes:
        seen, keyed = {}, {}
        for other in scenes:
            if other is s or other["trait"] != s["trait"]:
                continue
            for o in other["options"]:
                seen[o["kind"]] = seen.get(o["kind"], 0) + 1
                keyed[o["kind"]] = keyed.get(o["kind"], 0) + (o["option_id"] == keys[other["id"]])
        score = [(keyed.get(o["kind"], 0) + .25) / (seen.get(o["kind"], 0) + 1) for o in s["options"]]
        best = [o["option_id"] for o, x in zip(s["options"], score) if x == max(score)]
        total += (keys[s["id"]] in best) / len(best)
    return total / len(scenes)
