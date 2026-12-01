# How the run worked: FIXA32_79_030

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA32_79_030

Page: cote 79, scan 30. Written by tools/done.py from out/progress.log, 2026-12-01 15:33:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| a letter | 4 |

| decided by | places |
|---|---|
| PAGE | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:20:20 UTC  PLACES  places=4 pictures=3 his=0 placed_by_map=4
2026-12-01 15:20:32 UTC  CROP  P02 P02_c01.jpg scan_box=563,447,684,527 size=700x463
2026-12-01 15:20:33 UTC  CROP  P02 P02_c02.jpg scan_box=735,402,989,503 size=700x278
2026-12-01 15:20:33 UTC  CROP  P03 P03_c01.jpg scan_box=504,753,1020,908 size=700x210
2026-12-01 15:20:33 UTC  CROP  P03 P03_c02.jpg scan_box=1095,744,1424,867 size=700x262
2026-12-01 15:20:33 UTC  CROP  P03 P03_c03.jpg scan_box=586,910,885,1027 size=700x274
2026-12-01 15:20:33 UTC  CROP  P03 P03_c04.jpg scan_box=892,895,1184,985 size=700x216
2026-12-01 15:20:33 UTC  CROP  P05 P05_c01.jpg scan_box=1320,912,1614,1006 size=700x224
2026-12-01 15:20:33 UTC  CROP  P06 P06_c01.jpg scan_box=646,1225,975,1337 size=700x238
2026-12-01 15:20:43 UTC  READINGS  places=4 letters=7 seen_sha256=b330fc71e901350aed89b149bea06260cd3fb403dc59b28d5061e8174aea737f
2026-12-01 15:21:01 UTC  APPLY  places=4 changed=2 page_sha256=232d03240ca630a949a28bd760415a894b3e4d1e833d7763a75846c4fa242696 answers_sha256=ac255ca7943aa2a9ab8c0c1619c7aa8ac384e25a502d712a508cef0f88be42f4 unknown_commands=0
2026-12-01 15:21:14 UTC  DONE  all conditions hold
2026-12-01 15:33:19 UTC  DONE  all conditions hold
```
