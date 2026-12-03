# How the run worked: Q157x4_04_157-4_018

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_04_157-4_018

Page: cote 157-4, scan 18. Written by tools/done.py from out/progress.log, 2026-12-03 16:04:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:35:06 UTC  PLACES  places=11 pictures=6 his=0 placed_by_map=21
2026-12-03 15:35:46 UTC  CROP  P01 P01_c01.jpg scan_box=698,29,761,86 size=700x633
2026-12-03 15:35:46 UTC  CROP  P04 P04_c01.jpg scan_box=298,476,489,531 size=700x202
2026-12-03 15:35:46 UTC  CROP  P05 P05_c01.jpg scan_box=1127,636,1343,715 size=700x256
2026-12-03 15:35:47 UTC  CROP  P12 P12_c01.jpg scan_box=294,1433,393,1497 size=700x453
2026-12-03 15:35:47 UTC  CROP  P13 P13_c01.jpg scan_box=615,1455,1029,1571 size=700x196
2026-12-03 15:35:47 UTC  CROP  P14 P14_c01.jpg scan_box=1192,1480,1342,1552 size=700x336
2026-12-03 15:35:47 UTC  CROP  P16 P16_c01.jpg scan_box=425,1753,697,1824 size=700x183
2026-12-03 15:35:48 UTC  CROP  P17 P17_c01.jpg scan_box=554,1824,1066,1929 size=700x144
2026-12-03 15:35:48 UTC  CROP  P18 P18_c01.jpg scan_box=470,1952,651,2033 size=700x313
2026-12-03 15:35:48 UTC  CROP  P19 P19_c01.jpg scan_box=305,2105,532,2193 size=700x271
2026-12-03 15:35:48 UTC  CROP  P21 P21_c01.jpg scan_box=937,2226,1086,2321 size=700x446
2026-12-03 15:37:04 UTC  READINGS  places=11 letters=11 seen_sha256=5cddbf002073091d2cd6bfa60326a9860b2ae2ebe0dbcd141826757cd5ee4473
2026-12-03 15:38:46 UTC  CROP  P01 P01_c02.jpg scan_box=220,92,413,200 size=700x392 on=page.jpg
2026-12-03 15:39:52 UTC  APPLY  places=11 changed=10 page_sha256=b20ab27e76c59657445cde3943d38fdf246be42c02b9f4a1abaf917dba1645c4 answers_sha256=d3bd9be22d6795791edf5b0e39917a36d91be0653cfa5b9d5b1733f811367281 unknown_commands=0
2026-12-03 15:39:52 UTC  DONE  all conditions hold
2026-12-03 16:04:47 UTC  DONE  all conditions hold
```
