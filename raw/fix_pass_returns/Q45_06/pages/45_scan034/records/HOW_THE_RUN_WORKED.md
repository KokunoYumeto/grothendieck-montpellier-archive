# How the run worked: Q45_06_45_034

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q45_06_45_034

Page: cote 45, scan 34. Written by tools/done.py from out/progress.log, 2026-12-03 15:41:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 3 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:37:20 UTC  PLACES  places=5 pictures=4 his=0 placed_by_map=11
2026-12-03 15:37:52 UTC  CROP  P01 P01_c01.jpg scan_box=581,54,835,153 size=700x273
2026-12-03 15:37:52 UTC  CROP  P02 P02_c01.jpg scan_box=1272,90,1421,165 size=700x352
2026-12-03 15:37:52 UTC  CROP  P04 P04_c01.jpg scan_box=977,577,1368,651 size=700x132
2026-12-03 15:37:53 UTC  CROP  P04 P04_c02.jpg scan_box=916,830,1378,909 size=700x120
2026-12-03 15:37:53 UTC  CROP  P04 P04_c03.jpg scan_box=391,506,447,599 size=422x700
2026-12-03 15:37:53 UTC  CROP  P05 P05_c01.jpg scan_box=924,1245,1130,1346 size=700x343
2026-12-03 15:39:14 UTC  READINGS  places=5 letters=8 seen_sha256=d7675121dd562dd51b80c185a40ab30b959dfa0ee0cc2f98a1018d798e6e166c
2026-12-03 15:40:18 UTC  CROP  P03 P03_c01.jpg scan_box=388,322,501,425 size=700x638
2026-12-03 15:41:16 UTC  CROP  X01 X01_c01.jpg scan_box=576,2003,1138,2212 size=700x260 on=page.jpg
2026-12-03 15:41:16 UTC  CROP  X01 X01_c02.jpg scan_box=1113,1995,1743,2208 size=700x237 on=page.jpg
2026-12-03 15:41:58 UTC  APPLY  places=5 changed=4 page_sha256=5004b0019f1254646e0cfebcd87fdfbfd5bca455d0cf2773edf18aa918c67daa answers_sha256=11d47cf3e42e0dc1279524692ebce93823d695133ca7cb9821e30803d5890710 unknown_commands=0
2026-12-03 15:41:58 UTC  DONE  all conditions hold
```
