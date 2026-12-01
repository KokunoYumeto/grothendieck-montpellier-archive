# How the run worked: N34_01_34_023

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_01_34_023

Page: cote 34, scan 23. Written by tools/done.py from out/progress.log, 2026-12-01 18:08:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 17:59:30 UTC  PLACES  places=7 pictures=2 his=0 placed_by_map=7
2026-12-01 18:00:04 UTC  CROP  P04 P04_c01.jpg scan_box=1423,135,1602,213 size=700x305
2026-12-01 18:00:05 UTC  CROP  P06 P06_c01.jpg scan_box=989,218,1207,293 size=700x241
2026-12-01 18:00:05 UTC  CROP  P08 P08_c01.jpg scan_box=1532,314,1639,393 size=700x517
2026-12-01 18:00:05 UTC  CROP  P09 P09_c01.jpg scan_box=885,502,1020,579 size=700x399
2026-12-01 18:00:05 UTC  CROP  P10 P10_c01.jpg scan_box=1049,498,1176,573 size=700x413
2026-12-01 18:00:06 UTC  CROP  P11 P11_c01.jpg scan_box=274,597,828,694 size=700x123
2026-12-01 18:00:06 UTC  CROP  P11 P11_c02.jpg scan_box=771,581,1360,670 size=700x106
2026-12-01 18:00:06 UTC  CROP  P18 P18_c01.jpg scan_box=20,150,279,452 size=600x700 on=G01
2026-12-01 18:00:06 UTC  CROP  P18 P18_c02.jpg scan_box=32,288,225,451 size=700x591 on=G01
2026-12-01 18:00:57 UTC  READINGS  places=7 letters=14 seen_sha256=13d32c52f1effc6c3f151caebe8cf4d2b4ff7ce4bb2039403d0fca995891f675
2026-12-01 18:01:53 UTC  APPLY  places=7 changed=2 page_sha256=1e580ce76ca01f762830118a8608a655e15c0d029e79761c419ddd8b4d3dabc4 answers_sha256=6d92adc0c90e4b814b19603d775d75d90de83a3ddc7248b358b7444eaf899825 unknown_commands=0
2026-12-01 18:01:53 UTC  DONE  all conditions hold
2026-12-01 18:08:03 UTC  DONE  all conditions hold
```
