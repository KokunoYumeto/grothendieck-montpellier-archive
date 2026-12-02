# How the run worked: Q14_02_14_053

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q14_02_14_053

Page: cote 14, scan 53. Written by tools/done.py from out/progress.log, 2026-12-02 12:48:09 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 3 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:16:26 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=23
2026-12-02 12:17:32 UTC  CROP  P06 P06_c01.jpg scan_box=253,837,449,943 size=700x379
2026-12-02 12:17:32 UTC  CROP  P06 P06_c02.jpg scan_box=469,835,735,933 size=700x258
2026-12-02 12:17:33 UTC  CROP  P11 P11_c01.jpg scan_box=402,1207,536,1280 size=700x381
2026-12-02 12:17:33 UTC  CROP  P12 P12_c01.jpg scan_box=535,1193,782,1276 size=700x235
2026-12-02 12:17:33 UTC  CROP  P13 P13_c01.jpg scan_box=805,1201,921,1269 size=700x410
2026-12-02 12:17:34 UTC  CROP  P15 P15_c01.jpg scan_box=229,1313,350,1387 size=700x428
2026-12-02 12:17:34 UTC  CROP  P17 P17_c01.jpg scan_box=1210,1347,1395,1410 size=700x238
2026-12-02 12:17:35 UTC  CROP  P20 P20_c01.jpg scan_box=1079,1619,1171,1688 size=700x525
2026-12-02 12:17:35 UTC  CROP  P22 P22_c01.jpg scan_box=637,1903,928,1982 size=700x190
2026-12-02 12:17:35 UTC  CROP  P24 P24_c01.jpg scan_box=16,2014,225,2133 size=700x399 on=G05
2026-12-02 12:18:50 UTC  READINGS  places=10 letters=18 seen_sha256=c8738f2a45cbe5226d440a04b10b616b961e49b1cc74444eff179b2d79f17e8b
2026-12-02 12:20:35 UTC  APPLY  places=10 changed=7 page_sha256=7c1b5ec519683407117774468b6548fc25521eba09fb1fe23e04837b5cf7bb4c answers_sha256=62a14a0a6823b1fee84d34ce7e9b699be65eee99a71a11d2842940278e270384 unknown_commands=0
2026-12-02 12:20:35 UTC  DONE  all conditions hold
2026-12-02 12:44:01 UTC  APPLY  places=10 changed=6 page_sha256=89cb4054644eb4f83eabb31cd28517a49cabd12a33c7d947639dd5ac0ff605f9 answers_sha256=18f799544557b6b45b7a2624d74a2cae928ebd98f8bf044e95c9f0990f4aa81e unknown_commands=0
2026-12-02 12:44:02 UTC  DONE  all conditions hold
2026-12-02 12:48:09 UTC  DONE  all conditions hold
```
