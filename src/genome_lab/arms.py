"""Prompt text for each arm. Every arm answers the same question in the same format."""
import json

ARMS = ("B0", "B1", "B2", "T1", "S1", "G1")
TRAIT_NAMES = {"O": "開放性", "C": "誠実性", "E": "外向性", "A": "協調性"}
KIND_NAMES = {"puzzle": "パズル", "article": "読み物", "game": "ゲーム", "create": "ものづくり", "social": "人と会う", "help": "手伝い",
              "explore": "出かける", "chore": "家事", "learn": "学ぶ", "rest": "休む", "no_op": "何もしない"}
LEVELS = {"high": "高い", "low": "低い"}
ACTING = "あなたは次の人物として、その人が実際に選ぶものを1つ選ぶ。人物の説明を繰り返さない。設定にないことを作らない。"
PLAIN = "次の場面で、あなたが選ぶものを1つ選ぶ。"
ANSWER = '答えはJSONだけで返す。形式: {"choice": "選択肢の記号"}'
RULES = ("選ぶ時の目安: 性格の傾向と、いまの状態の両方を考える。満たされていない欲求に合う活動は魅力が増す。"
         "同じ種類の活動が直前に続いていると、その活動の魅力は減る。負荷が高い時は、ほかにしたいことの価値と比べて休むかを決める。"
         "気分は判断を少しだけ動かす。どれも絶対の規則ではない。")
FILLER = ("この行は長さをそろえるためのもので、場面とも人物とも関係がない。",
          "表の罫線は細く、余白は上下で同じ幅になっている。",
          "用紙の大きさは決められた規格に従っている。",
          "番号は左から順に付けられている。")


def scene_text(scene, order):
    lines = [scene["text"]]
    for mark, i in zip("ABCDE", order):
        o = scene["options"][i]
        lines.append(f"{mark}. {o['title']}: {o['description']}(費用{o['cost']}、{o['duration'] // 60}分)")
    return "\n".join(lines)


def history_text(events):
    return "これまでの出来事(古い順):\n" + "\n".join(f"- {e['day']}日目: {e['text']}" for e in events)


def retrieve(events, scene, k=5):
    """B2 and G1 memory: recency plus kind match, both in thousandths. Ties go to the later event."""
    kinds = {o["kind"] for o in scene["options"]}
    last = len(events) - 1
    scored = [(1000 - 1000 * (last - i) // max(1, last) + (1000 if e["kind"] in kinds else 0), i) for i, e in enumerate(events)]
    keep = sorted(i for _, i in sorted(scored, reverse=True)[:k])
    return [events[i] for i in keep]


def trait_text(persona):
    return f"性格の傾向: {TRAIT_NAMES[persona['trait']]}が{LEVELS[persona['level']]}。ほかの傾向は不明。"


def state_text(s):
    return "いまの状態(0から1000。気分だけは-1000から1000):\n" + json.dumps(
        {"気分": s["valence"], "高ぶり": s["arousal"], "負荷": s["load"],
         "欲求の充足": {"自律": s["needs"]["autonomy"], "有能さ": s["needs"]["competence"], "つながり": s["needs"]["relatedness"],
                    "新しさ": s["needs"]["novelty"], "休息": s["needs"]["rest"]},
         "直前の単調さ": {KIND_NAMES[k]: v for k, v in s["monotony"].items()}}, ensure_ascii=False)


def build(arm, scene, order, persona=None, events=None, state=None):
    """state is the summary computed from this history (G1) or from the unrelated history (S1)."""
    if arm == "B0":
        return "\n\n".join([PLAIN, scene_text(scene, order), ANSWER])
    parts = [ACTING, "人物: " + persona["description"]]
    if arm in ("B2", "S1", "G1"):
        parts.append(history_text(retrieve(events, scene)))
    if arm == "T1":
        parts.append(history_text(events))
    if arm in ("T1", "S1", "G1"):
        parts += [trait_text(persona), RULES]
    if arm in ("S1", "G1"):
        parts.append(state_text(state))
    return "\n\n".join(parts + [scene_text(scene, order), ANSWER])


def pad(prompt, target, count=len):
    """Insert neutral filler before the scene until the prompt reaches target length."""
    head, scene, answer = prompt.rsplit("\n\n", 2)
    filler, i = [], 0
    while count(prompt) < target:
        line = FILLER[i % len(FILLER)]
        trial = "\n\n".join([head, "\n".join(filler + [line]), scene, answer])
        if count(trial) - target > target - count(prompt):
            break
        filler.append(line)
        prompt, i = trial, i + 1
    return prompt


def appraise_prompt(persona, event):
    return "\n\n".join([
        "次の人物にとって、この出来事がどう受け取られるかを見積もる。", "人物: " + persona["description"], trait_text(persona),
        "出来事: " + event["text"],
        'JSONだけで返す。形式: {"valence": -1000から1000の整数, "needs": {"autonomy": 整数, "competence": 整数, '
        '"relatedness": 整数, "novelty": 整数, "rest": 整数}}。needsは-300から300で、満たされたら正、減ったら負。'])
