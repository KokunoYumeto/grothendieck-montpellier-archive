# How the run worked: Q157x1_53_157-1_269

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_53_157-1_269

Page: cote 157-1, scan 269. Written by tools/done.py from out/progress.log, 2026-12-03 18:50:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:44:45 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=19
2026-12-03 18:45:18 UTC  CROP  P02 P02_c01.jpg scan_box=1130,310,1528,418 size=700x190
2026-12-03 18:45:18 UTC  CROP  P06 P06_c01.jpg scan_box=1072,1024,1210,1119 size=700x482
2026-12-03 18:45:18 UTC  CROP  P07 P07_c01.jpg scan_box=1353,1010,1561,1086 size=700x256
2026-12-03 18:45:18 UTC  CROP  P08 P08_c01.jpg scan_box=1062,1098,1484,1202 size=700x173
2026-12-03 18:45:19 UTC  CROP  P13 P13_c01.jpg scan_box=748,1517,1154,1640 size=700x212
2026-12-03 18:45:19 UTC  CROP  P14 P14_c01.jpg scan_box=1169,1629,1251,1717 size=652x700
2026-12-03 18:45:19 UTC  CROP  P15 P15_c01.jpg scan_box=273,1767,845,1874 size=700x131
2026-12-03 18:45:19 UTC  CROP  P17 P17_c01.jpg scan_box=291,2006,665,2122 size=700x217
2026-12-03 18:46:11 UTC  READINGS  places=8 letters=8 seen_sha256=9f26caefd70ed12b357220971002ee50eba75731f9c78f16f327e7ac31bc9748
2026-12-03 18:47:01 UTC  APPLY  places=8 changed=4 page_sha256=47a03c64abde85b2389daa2eefab2ee9eed92111c630ec4eb0f236764cf966e9 answers_sha256=30c4f500cf8c9bb340061847eff7bfccd5978a6163924a969c9d2241a2e848ac unknown_commands=0
2026-12-03 18:47:01 UTC  DONE  all conditions hold
2026-12-03 18:50:32 UTC  DONE  all conditions hold
```
