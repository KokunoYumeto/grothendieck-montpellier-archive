# How the run worked: Q157x2_02_157-2_010

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_02_157-2_010

Page: cote 157-2, scan 10. Written by tools/done.py from out/progress.log, 2026-12-03 17:15:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:11:09 UTC  PLACES  places=7 pictures=6 his=0 placed_by_map=13
2026-12-03 17:12:07 UTC  CROP  P01 P01_c01.jpg scan_box=1453,75,1661,163 size=700x296
2026-12-03 17:12:07 UTC  CROP  P02 P02_c01.jpg scan_box=353,173,539,273 size=700x376
2026-12-03 17:12:08 UTC  CROP  P05 P05_c01.jpg scan_box=807,900,1041,967 size=700x200
2026-12-03 17:12:08 UTC  CROP  P08 P08_c01.jpg scan_box=564,1670,760,1766 size=700x343
2026-12-03 17:12:08 UTC  CROP  P08 P08_c02.jpg scan_box=1327,1712,1486,1821 size=700x480
2026-12-03 17:12:08 UTC  CROP  P08 P08_c03.jpg scan_box=1368,1849,1504,1927 size=700x401
2026-12-03 17:12:08 UTC  CROP  P09 P09_c01.jpg scan_box=424,2017,525,2087 size=700x485
2026-12-03 17:12:09 UTC  CROP  P10 P10_c01.jpg scan_box=713,1969,949,2086 size=700x347
2026-12-03 17:12:09 UTC  CROP  P13 P13_c01.jpg scan_box=1198,2247,1326,2335 size=700x481
2026-12-03 17:13:25 UTC  READINGS  places=7 letters=7 seen_sha256=1b59789aa181c7aeff948c5fcd383b0d9f6d66bfb90745a0dd5e54f4dd55fd5f
2026-12-03 17:14:44 UTC  CROP  X01 X01_c01.jpg scan_box=860,2101,965,2159 size=700x387 on=G06
2026-12-03 17:15:20 UTC  APPLY  places=7 changed=5 page_sha256=7893ef5660a059c8083df239cbff865010d1ae68819818648cecd51f7665a858 answers_sha256=75e08a58741c18912ccb5b443ce281bfca811ecdbef427fd24bc5533207fca58 unknown_commands=0
2026-12-03 17:15:20 UTC  DONE  all conditions hold
```
