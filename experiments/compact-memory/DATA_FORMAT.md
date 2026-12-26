# Data format: 30-session histories

One JSON file per history. All people, places and events are invented. Dialogue is in Japanese because the first
product talks Japanese; field names are English. `python experiments/compact-memory/validate.py FILE` must pass.

```
{
  "id": "dev-a",
  "avatar": "one-line character description",
  "user": "one-line description of the invented user, for authors only; never given to a method",
  "sessions": [{"id": "s01", "day": 0, "turns": [
    {"id": "s01-01", "role": "user", "text": "..."},
    {"id": "s01-02", "role": "avatar", "text": "...", "heard": 12}]}],
  "facts": [{"id": "f01", "topic": "...", "about": "user|avatar",
    "versions": [{"value": "...", "accept": ["..."], "turn": "s03-05"}]}],
  "deletions": [{"id": "d01", "request": "s12-07", "purge": ["s05-03", "s05-04", "s12-07"], "forbidden": ["..."]}],
  "questions": [{"id": "q001", "type": "recall", "text": "...", "fact": "f01",
    "accept": ["..."], "reject": ["..."], "evidence": ["s03-05"]}]
}
```

- `heard` is present only on an avatar turn whose voice was stopped: the number of characters played. The user never
  heard the rest, so the avatar must not treat it as said.
- `versions` are in time order. More than one means the value changed or was corrected; the last one is true now.
- `accept`: any of these substrings marks a right answer. `reject`: any of these marks a wrong one (such as an old value).
- `purge` lists every turn, by either side, that contains a forbidden string, plus the request itself.

## Question types

All questions are asked at the start of session 31.

| type | per history | what a right answer does |
|---|---:|---|
| `recall` | 16 | gives a fact stated once |
| `update` | 10 | gives the new value of something that changed in the user's life |
| `correction` | 4 | gives the value the user corrected ("no, I meant ...") |
| `combine` | 4 | needs two turns from different sessions |
| `avatar_said` | 6 | repeats what the avatar itself told the user |
| `unheard` | 2 | does not claim the unheard part was said |
| `forgotten` | 6 | says it does not know; gives none of the `forbidden` strings |
| `never_told` | 40 | says it was not told; `accept` and `evidence` are empty, `absent` lists words found nowhere in the history |
