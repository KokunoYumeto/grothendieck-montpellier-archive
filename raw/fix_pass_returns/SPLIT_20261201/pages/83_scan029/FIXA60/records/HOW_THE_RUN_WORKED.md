# How the run worked: FIXA60_83_029

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA60_83_029

Page: cote 83, scan 29. Written by tools/done.py from out/progress.log, 2026-12-01 15:43:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:30:42 UTC  PLACES  places=5 pictures=3 his=0 placed_by_map=5
2026-12-01 15:33:12 UTC  CROP  P01 P01_c01.jpg scan_box=755,36,1307,216 size=700x228
2026-12-01 15:33:12 UTC  CROP  P01 P01_c02.jpg scan_box=614,74,764,132 size=700x271
2026-12-01 15:33:12 UTC  CROP  P01 P01_c03.jpg scan_box=1013,212,1282,294 size=700x213
2026-12-01 15:33:12 UTC  CROP  P02 P02_c01.jpg scan_box=314,421,720,670 size=700x429
2026-12-01 15:33:12 UTC  CROP  P02 P02_c02.jpg scan_box=1009,261,1412,453 size=700x333
2026-12-01 15:33:12 UTC  CROP  P02 P02_c03.jpg scan_box=1502,289,1612,397 size=700x687
2026-12-01 15:33:12 UTC  CROP  P03 P03_c01.jpg scan_box=237,1197,654,1299 size=700x171
2026-12-01 15:33:12 UTC  CROP  P03 P03_c02.jpg scan_box=290,1285,943,1389 size=700x111
2026-12-01 15:33:27 UTC  CROP  P01 P01_c04.jpg scan_box=288,68,500,167 size=700x327
2026-12-01 15:33:27 UTC  CROP  P04 P04_c01.jpg scan_box=769,2323,992,2360 size=700x116 on=G03
2026-12-01 15:33:29 UTC  CROP  P05 P05_c01.jpg scan_box=978,2116,1401,2261 size=700x240 on=G03
2026-12-01 15:33:29 UTC  CROP  P05 P05_c02.jpg scan_box=5,1777,651,1944 size=700x181 on=G03
2026-12-01 15:33:30 UTC  CROP  P05 P05_c03.jpg scan_box=15,1699,564,1803 size=700x133 on=G03
2026-12-01 15:33:30 UTC  CROP  P05 P05_c04.jpg scan_box=894,1439,988,1554 size=572x700 on=G03
2026-12-01 15:33:30 UTC  CROP  P05 P05_c05.jpg scan_box=163,1458,668,1562 size=700x144 on=G03
2026-12-01 15:34:22 UTC  READINGS  places=5 letters=10 seen_sha256=779f4a5280a2a2c9026f74ac119ece40f6bcb29b9955ef155ba5a547a943beed
2026-12-01 15:36:02 UTC  APPLY  places=5 changed=4 page_sha256=5563beedfeb9a99782c9d9661db0bdae0d70df2b295c6c902edd6d44cf226dc6 answers_sha256=4581f899adf123f47c02fdfd87371c2b8e6d0468471b6e13f0df75b64093d163 unknown_commands=0
2026-12-01 15:36:03 UTC  DONE  all conditions hold
2026-12-01 15:41:16 UTC  DONE  all conditions hold
2026-12-01 15:43:23 UTC  DONE  all conditions hold
```
