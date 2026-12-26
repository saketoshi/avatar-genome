# Coverage, heldout histories

Percent of questions. `residue` is the number of blocks holding deleted wording. Tokenizer: Qwen3.5-4B.

- test-a: whole history 12,923 tokens
- test-b: whole history 11,311 tokens

| limit | method | covered | stale_only | residue | recall | update | correction | avatar_said | combine |
|---|---|---|---|---|---|---|---|---|---|
| 500 | nothing | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 500 | recent | 5 | 0 | 0 | 9 | 5 | 0 | 0 | 0 |
| 500 | by_exchange | 29 | 18 | 0 | 25 | 30 | 12 | 50 | 25 |
| 500 | by_session | 20 | 32 | 0 | 19 | 5 | 38 | 50 | 0 |
| 500 | found_and_recent | 25 | 14 | 0 | 19 | 30 | 0 | 50 | 25 |
| 500 | by_exchange_e5 | 68 | 14 | 0 | 75 | 60 | 88 | 83 | 12 |
| 500 | by_session_e5 | 32 | 36 | 0 | 41 | 20 | 62 | 33 | 0 |
| 500 | by_exchange_both | 48 | 29 | 0 | 50 | 40 | 38 | 75 | 25 |
| 1000 | nothing | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1000 | recent | 10 | 4 | 0 | 12 | 20 | 0 | 0 | 0 |
| 1000 | by_exchange | 42 | 14 | 0 | 38 | 45 | 25 | 67 | 38 |
| 1000 | by_session | 35 | 36 | 0 | 41 | 20 | 38 | 58 | 12 |
| 1000 | found_and_recent | 40 | 11 | 0 | 34 | 45 | 25 | 67 | 25 |
| 1000 | by_exchange_e5 | 81 | 7 | 0 | 88 | 80 | 100 | 83 | 38 |
| 1000 | by_session_e5 | 51 | 32 | 0 | 56 | 50 | 75 | 42 | 25 |
| 1000 | by_exchange_both | 71 | 14 | 0 | 72 | 60 | 88 | 83 | 62 |
| 1500 | nothing | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1500 | recent | 21 | 4 | 0 | 19 | 35 | 25 | 17 | 0 |
| 1500 | by_exchange | 52 | 21 | 0 | 50 | 55 | 38 | 75 | 38 |
| 1500 | by_session | 50 | 21 | 0 | 41 | 55 | 50 | 67 | 50 |
| 1500 | found_and_recent | 46 | 11 | 0 | 41 | 50 | 25 | 75 | 38 |
| 1500 | by_exchange_e5 | 86 | 7 | 0 | 94 | 80 | 100 | 83 | 62 |
| 1500 | by_session_e5 | 65 | 25 | 0 | 62 | 65 | 100 | 67 | 38 |
| 1500 | by_exchange_both | 79 | 11 | 0 | 81 | 75 | 88 | 83 | 62 |
| 2000 | nothing | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2000 | recent | 25 | 4 | 0 | 19 | 50 | 25 | 17 | 0 |
| 2000 | by_exchange | 56 | 18 | 0 | 53 | 60 | 38 | 75 | 50 |
| 2000 | by_session | 56 | 29 | 0 | 53 | 60 | 50 | 67 | 50 |
| 2000 | found_and_recent | 55 | 18 | 0 | 53 | 60 | 38 | 75 | 38 |
| 2000 | by_exchange_e5 | 90 | 7 | 0 | 94 | 80 | 100 | 83 | 100 |
| 2000 | by_session_e5 | 74 | 21 | 0 | 72 | 70 | 100 | 83 | 50 |
| 2000 | by_exchange_both | 86 | 4 | 0 | 91 | 80 | 100 | 83 | 75 |
| 3000 | nothing | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3000 | recent | 38 | 0 | 0 | 28 | 70 | 25 | 33 | 12 |
| 3000 | by_exchange | 61 | 18 | 0 | 56 | 65 | 50 | 75 | 62 |
| 3000 | by_session | 69 | 11 | 0 | 53 | 85 | 75 | 75 | 75 |
| 3000 | found_and_recent | 61 | 11 | 0 | 53 | 75 | 50 | 75 | 50 |
| 3000 | by_exchange_e5 | 92 | 4 | 0 | 94 | 90 | 100 | 83 | 100 |
| 3000 | by_session_e5 | 85 | 7 | 0 | 81 | 90 | 100 | 83 | 75 |
| 3000 | by_exchange_both | 90 | 7 | 0 | 91 | 90 | 100 | 83 | 88 |
| 4000 | nothing | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 4000 | recent | 44 | 0 | 0 | 31 | 85 | 25 | 42 | 12 |
| 4000 | by_exchange | 64 | 18 | 0 | 62 | 65 | 50 | 75 | 62 |
| 4000 | by_session | 71 | 7 | 0 | 56 | 90 | 75 | 75 | 75 |
| 4000 | found_and_recent | 66 | 11 | 0 | 59 | 75 | 50 | 75 | 75 |
| 4000 | by_exchange_e5 | 95 | 4 | 0 | 94 | 95 | 100 | 92 | 100 |
| 4000 | by_session_e5 | 91 | 4 | 0 | 88 | 95 | 100 | 92 | 88 |
| 4000 | by_exchange_both | 95 | 4 | 0 | 97 | 95 | 100 | 83 | 100 |
| 6000 | nothing | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 6000 | recent | 61 | 0 | 0 | 41 | 100 | 38 | 67 | 62 |
| 6000 | by_exchange | 70 | 21 | 0 | 66 | 65 | 62 | 92 | 75 |
| 6000 | by_session | 81 | 7 | 0 | 66 | 90 | 75 | 100 | 100 |
| 6000 | found_and_recent | 76 | 7 | 0 | 62 | 80 | 88 | 92 | 88 |
| 6000 | by_exchange_e5 | 98 | 0 | 0 | 97 | 100 | 100 | 92 | 100 |
| 6000 | by_session_e5 | 96 | 0 | 0 | 94 | 100 | 100 | 100 | 88 |
| 6000 | by_exchange_both | 95 | 4 | 0 | 97 | 95 | 100 | 83 | 100 |
