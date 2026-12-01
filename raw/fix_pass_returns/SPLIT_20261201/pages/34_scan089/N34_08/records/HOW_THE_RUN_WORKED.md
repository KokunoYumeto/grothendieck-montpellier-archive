# How the run worked: N34_08_34_089

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_08_34_089

Page: cote 34, scan 89. Written by tools/done.py from out/progress.log, 2026-12-01 18:06:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 2 |

| decided by | places |
|---|---|
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 17:41:24 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=14
2026-12-01 17:42:09 UTC  CROP  P02 P02_c01.jpg scan_box=1234,65,1367,117 size=700x274
2026-12-01 17:42:10 UTC  CROP  P03 P03_c01.jpg scan_box=629,235,783,333 size=700x445
2026-12-01 17:42:11 UTC  CROP  P03 P03_c02.jpg scan_box=995,226,1134,341 size=700x579
2026-12-01 17:42:13 UTC  CROP  P03 P03_c03.jpg scan_box=1133,240,1396,346 size=700x282
2026-12-01 17:42:13 UTC  CROP  P08 P08_c01.jpg scan_box=1006,596,1217,661 size=700x216
2026-12-01 17:42:14 UTC  CROP  P12 P12_c01.jpg scan_box=346,705,798,860 size=700x240
2026-12-01 17:42:15 UTC  CROP  P14 P14_c01.jpg scan_box=750,851,889,928 size=700x388
2026-12-01 17:42:16 UTC  CROP  P24 P24_c01.jpg scan_box=1066,1320,1162,1391 size=700x518
2026-12-01 17:42:17 UTC  CROP  P27 P27_c01.jpg scan_box=520,1472,807,1572 size=700x244
2026-12-01 17:42:18 UTC  CROP  P31 P31_c01.jpg scan_box=435,1671,532,1747 size=700x548
2026-12-01 17:42:52 UTC  READINGS  places=8 letters=15 seen_sha256=725969a884c605c12b33711f86fc6ee231c8f2d35a34304be43c02575324e84b
2026-12-01 17:43:31 UTC  CROP  P02 P02_c02.jpg scan_box=235,189,309,236 size=700x445
2026-12-01 17:44:22 UTC  APPLY  places=8 changed=4 page_sha256=930b060f7356832eb92d58f916b2ff7f6c74f843b131fc3fdd2612e7dcae5b19 answers_sha256=22269c6302d9b03a190f2c016bc6f25073317cf300107f96e11eb3c7cce01b41 unknown_commands=0
2026-12-01 17:44:24 UTC  DONE  all conditions hold
2026-12-01 18:06:57 UTC  DONE  all conditions hold
```
