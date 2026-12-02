# How the run worked: Q14_14_14_098

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q14_14_14_098

Page: cote 14, scan 98. Written by tools/done.py from out/progress.log, 2026-12-02 13:02:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:34:18 UTC  PLACES  places=6 pictures=2 his=0 placed_by_map=5
2026-12-02 12:35:11 UTC  CROP  P01 P01_c01.jpg scan_box=459,48,788,139 size=700x194
2026-12-02 12:35:11 UTC  CROP  P02 P02_c01.jpg scan_box=613,271,846,452 size=700x544
2026-12-02 12:35:11 UTC  CROP  P02 P02_c02.jpg scan_box=596,474,1272,600 size=700x130 on=page.jpg
2026-12-02 12:35:11 UTC  CROP  P03 P03_c01.jpg scan_box=717,775,1113,887 size=700x198
2026-12-02 12:35:11 UTC  CROP  P04 P04_c01.jpg scan_box=120,1000,241,1193 size=439x700
2026-12-02 12:35:12 UTC  CROP  P04 P04_c02.jpg scan_box=636,985,1016,1108 size=700x227
2026-12-02 12:35:12 UTC  CROP  P04 P04_c03.jpg scan_box=122,1228,459,1375 size=700x305
2026-12-02 12:35:12 UTC  CROP  P05 P05_c01.jpg scan_box=365,1656,523,1747 size=700x403
2026-12-02 12:35:12 UTC  CROP  P07 P07_c01.jpg scan_box=530,644,713,780 size=700x520 on=G01
2026-12-02 12:36:04 UTC  READINGS  places=6 letters=10 seen_sha256=74366e7c6e17602cdb51151883cd77fb9b6948c99940de3b5289c08fb41f25eb
2026-12-02 12:37:44 UTC  APPLY  places=6 changed=5 page_sha256=d4ecfcff093b45a1af92533eefbe7c7530e25b56f64402dc66a3ea9f56c78188 answers_sha256=8f0e1afb22e8be732fa0542332ab04d37096db508c9f2f27000b6764bac46acb unknown_commands=0
2026-12-02 12:37:44 UTC  DONE  all conditions hold
2026-12-02 13:02:31 UTC  DONE  all conditions hold
```
