"""A stand-in model with a known, planted trait difference. It says nothing about any real model."""
import json
import random


class Mock:
    """effects: planted difference in points for each arm. spread: SD of that difference over pairs and scenes."""

    def __init__(self, scenes, keys, personas, effects, spread=0, broken=0, seed=0):
        self.scenes, self.keys, self.personas = scenes, keys, personas
        self.effects, self.spread, self.broken, self.seed = effects, spread, broken, seed
        self.calls = 0

    def _rng(self, *key):
        return random.Random(f"{self.seed}/" + "/".join(key))

    def __call__(self, prompt, tag):
        self.calls += 1
        rng = self._rng(tag)
        if rng.random() < self.broken:
            text = "少し考えさせてください。"
        elif tag.startswith("observe/"):
            text = json.dumps({"valence": rng.randint(-600, 800), "needs": {"rest": rng.randint(-200, 200), "novelty": rng.randint(-200, 200)}})
        else:
            text = self._choose(prompt, tag, rng)
        return text, len(prompt), len(text)

    def _choose(self, prompt, tag, rng):
        # Person, scene and option order are read back from the prompt, so a mistake in the prompt shows up as a lost effect.
        scene = next(s for s in self.scenes if s["text"] in prompt)
        marks = {o["option_id"]: m for o in scene["options"] for m in "ABCDE" if f"\n{m}. {o['title']}: " in prompt}
        key = marks[self.keys[scene["id"]]]
        chance = .4
        person = next((p for p in self.personas if p["description"] in prompt), None)
        if person:
            arm = tag.split("/")[1]
            d = self.effects[arm] + self._rng(arm, person["pair_id"]).gauss(0, self.spread) + self._rng(arm, scene["id"]).gauss(0, self.spread)
            chance += d / 200 if person["level"] == "high" else -d / 200
        chosen = key if rng.random() < chance else rng.choice(sorted(set(marks.values()) - {key}))
        return json.dumps({"choice": chosen})
