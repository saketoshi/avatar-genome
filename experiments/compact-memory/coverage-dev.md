# Coverage, dev histories

Percent of questions. `residue` is the number of blocks holding deleted wording. Tokenizer: Qwen3.5-4B.

- dev-a: whole history 10,686 tokens
- dev-b: whole history 11,281 tokens

| limit | method | covered | stale_only | residue | recall | update | correction | avatar_said | combine |
|---|---|---|---|---|---|---|---|---|---|
| 500 | nothing | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 500 | recent | 2 | 0 | 0 | 0 | 5 | 12 | 0 | 0 |
| 500 | by_exchange | 32 | 32 | 0 | 28 | 35 | 12 | 50 | 38 |
| 500 | by_session | 26 | 25 | 0 | 31 | 10 | 12 | 67 | 0 |
| 500 | found_and_recent | 29 | 29 | 0 | 25 | 25 | 12 | 50 | 38 |
| 500 | by_exchange_e5 | 71 | 21 | 0 | 72 | 70 | 75 | 75 | 62 |
| 500 | by_session_e5 | 35 | 32 | 0 | 41 | 25 | 38 | 58 | 0 |
| 500 | by_exchange_both | 52 | 25 | 0 | 50 | 50 | 62 | 58 | 50 |
| 1000 | nothing | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1000 | recent | 9 | 0 | 0 | 12 | 10 | 12 | 0 | 0 |
| 1000 | by_exchange | 42 | 21 | 0 | 34 | 45 | 38 | 58 | 50 |
| 1000 | by_session | 38 | 32 | 0 | 41 | 20 | 38 | 75 | 12 |
| 1000 | found_and_recent | 36 | 32 | 0 | 34 | 35 | 25 | 50 | 38 |
| 1000 | by_exchange_e5 | 85 | 14 | 0 | 84 | 85 | 88 | 83 | 88 |
| 1000 | by_session_e5 | 65 | 18 | 0 | 62 | 60 | 88 | 83 | 38 |
| 1000 | by_exchange_both | 70 | 18 | 0 | 62 | 75 | 88 | 83 | 50 |
| 1500 | nothing | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1500 | recent | 15 | 0 | 0 | 19 | 20 | 12 | 8 | 0 |
| 1500 | by_exchange | 48 | 25 | 0 | 41 | 50 | 50 | 58 | 50 |
| 1500 | by_session | 44 | 36 | 0 | 47 | 20 | 50 | 75 | 38 |
| 1500 | found_and_recent | 44 | 25 | 0 | 34 | 45 | 50 | 58 | 50 |
| 1500 | by_exchange_e5 | 91 | 11 | 0 | 94 | 90 | 88 | 92 | 88 |
| 1500 | by_session_e5 | 74 | 18 | 0 | 81 | 65 | 88 | 83 | 38 |
| 1500 | by_exchange_both | 80 | 18 | 0 | 72 | 80 | 88 | 92 | 88 |
| 2000 | nothing | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2000 | recent | 21 | 0 | 0 | 19 | 30 | 25 | 17 | 12 |
| 2000 | by_exchange | 51 | 25 | 0 | 47 | 50 | 50 | 67 | 50 |
| 2000 | by_session | 52 | 32 | 0 | 56 | 40 | 50 | 75 | 38 |
| 2000 | found_and_recent | 49 | 25 | 0 | 41 | 50 | 62 | 58 | 50 |
| 2000 | by_exchange_e5 | 94 | 7 | 0 | 97 | 95 | 88 | 92 | 88 |
| 2000 | by_session_e5 | 78 | 11 | 0 | 84 | 75 | 88 | 83 | 38 |
| 2000 | by_exchange_both | 86 | 14 | 0 | 84 | 85 | 88 | 92 | 88 |
| 3000 | nothing | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3000 | recent | 29 | 4 | 0 | 28 | 35 | 25 | 25 | 25 |
| 3000 | by_exchange | 59 | 21 | 0 | 50 | 60 | 75 | 75 | 50 |
| 3000 | by_session | 62 | 29 | 0 | 62 | 55 | 62 | 75 | 62 |
| 3000 | found_and_recent | 59 | 21 | 0 | 50 | 55 | 88 | 75 | 50 |
| 3000 | by_exchange_e5 | 94 | 7 | 0 | 97 | 95 | 88 | 92 | 88 |
| 3000 | by_session_e5 | 85 | 7 | 0 | 91 | 80 | 100 | 83 | 62 |
| 3000 | by_exchange_both | 94 | 7 | 0 | 94 | 95 | 88 | 92 | 100 |
| 4000 | nothing | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 4000 | recent | 42 | 0 | 0 | 34 | 65 | 38 | 42 | 25 |
| 4000 | by_exchange | 62 | 25 | 0 | 56 | 60 | 75 | 75 | 62 |
| 4000 | by_session | 69 | 25 | 0 | 69 | 60 | 75 | 83 | 62 |
| 4000 | found_and_recent | 65 | 21 | 0 | 62 | 60 | 88 | 75 | 50 |
| 4000 | by_exchange_e5 | 95 | 4 | 0 | 97 | 100 | 88 | 92 | 88 |
| 4000 | by_session_e5 | 90 | 4 | 0 | 94 | 85 | 100 | 92 | 75 |
| 4000 | by_exchange_both | 95 | 7 | 0 | 97 | 95 | 88 | 92 | 100 |
| 6000 | nothing | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 6000 | recent | 64 | 0 | 0 | 53 | 90 | 75 | 50 | 50 |
| 6000 | by_exchange | 78 | 14 | 0 | 72 | 80 | 88 | 83 | 75 |
| 6000 | by_session | 76 | 25 | 0 | 84 | 65 | 75 | 83 | 62 |
| 6000 | found_and_recent | 78 | 14 | 0 | 75 | 80 | 88 | 83 | 62 |
| 6000 | by_exchange_e5 | 96 | 4 | 0 | 100 | 100 | 88 | 92 | 88 |
| 6000 | by_session_e5 | 96 | 4 | 0 | 100 | 90 | 100 | 100 | 88 |
| 6000 | by_exchange_both | 98 | 4 | 0 | 100 | 100 | 88 | 92 | 100 |
