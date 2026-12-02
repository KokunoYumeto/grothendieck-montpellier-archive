# How the run worked: Q127_02_127_012

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q127_02_127_012

Page: cote 127, scan 12. Written by tools/done.py from out/progress.log, 2026-12-02 12:01:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 1 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:51:45 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=6
2026-12-02 11:53:04 UTC  CROP  P01 P01_c01.jpg scan_box=361,79,540,156 size=700x301
2026-12-02 11:53:04 UTC  CROP  P02 P02_c01.jpg scan_box=749,147,1128,244 size=700x179
2026-12-02 11:53:04 UTC  CROP  P03 P03_c01.jpg scan_box=942,405,1434,570 size=700x235
2026-12-02 11:53:04 UTC  CROP  P04 P04_c01.jpg scan_box=737,710,1219,844 size=700x195
2026-12-02 11:53:05 UTC  CROP  P04 P04_c02.jpg scan_box=230,1184,586,1316 size=700x260
2026-12-02 11:53:05 UTC  CROP  P05 P05_c01.jpg scan_box=554,1358,1044,1489 size=700x187
2026-12-02 11:53:05 UTC  CROP  P06 P06_c01.jpg scan_box=260,1590,735,1700 size=700x162
2026-12-02 11:53:05 UTC  CROP  P07 P07_c01.jpg scan_box=53,1691,543,2085 size=700x563 on=G05
2026-12-02 11:53:06 UTC  CROP  P08 P08_c01.jpg scan_box=831,1778,1433,2114 size=700x391 on=G05
2026-12-02 11:54:00 UTC  CROP  P04 P04_c03.jpg scan_box=634,924,1014,1058 size=700x247
2026-12-02 11:54:00 UTC  CROP  P07 P07_c02.jpg scan_box=379,1740,582,2042 size=471x700 on=G05
2026-12-02 11:55:17 UTC  READINGS  places=8 letters=14 seen_sha256=f8ca184d88a2cd34322d4a683bb3bde43e77f07efeb0aa0fe75db8434f44e3bd
2026-12-02 11:59:18 UTC  APPLY  places=8 changed=5 page_sha256=85722196d899fb01d6b5730c9ad3bd09ae9f3a35bdf29dacdafc430ef7fb17a6 answers_sha256=f8a1267006e328dbbb89416bc798e6732e5e18c6d3ccbc290379984f9708a575 unknown_commands=0
2026-12-02 11:59:19 UTC  DONE  all conditions hold
2026-12-02 12:01:19 UTC  DONE  all conditions hold
```
