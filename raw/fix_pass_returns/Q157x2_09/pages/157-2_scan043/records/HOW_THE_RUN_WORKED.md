# How the run worked: Q157x2_09_157-2_043

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_09_157-2_043

Page: cote 157-2, scan 43. Written by tools/done.py from out/progress.log, 2026-12-03 15:29:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:25:18 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=27
2026-12-03 15:25:54 UTC  CROP  P04 P04_c01.jpg scan_box=344,285,547,431 size=700x503
2026-12-03 15:25:54 UTC  CROP  P04 P04_c02.jpg scan_box=925,273,1231,407 size=700x307
2026-12-03 15:25:55 UTC  CROP  P04 P04_c03.jpg scan_box=952,408,1268,474 size=700x146
2026-12-03 15:25:55 UTC  CROP  P05 P05_c01.jpg scan_box=237,544,546,632 size=700x199 on=G02
2026-12-03 15:25:55 UTC  CROP  P08 P08_c01.jpg scan_box=457,732,651,830 size=700x354
2026-12-03 15:25:56 UTC  CROP  P10 P10_c01.jpg scan_box=220,994,918,1121 size=700x127
2026-12-03 15:25:56 UTC  CROP  P11 P11_c01.jpg scan_box=595,1044,1043,1180 size=700x212
2026-12-03 15:25:57 UTC  CROP  P11 P11_c02.jpg scan_box=509,1127,789,1212 size=700x212
2026-12-03 15:25:57 UTC  CROP  P14 P14_c01.jpg scan_box=1464,1407,1663,1474 size=700x236
2026-12-03 15:25:57 UTC  CROP  P14 P14_c02.jpg scan_box=246,1519,858,1636 size=700x134
2026-12-03 15:25:57 UTC  CROP  P20 P20_c01.jpg scan_box=440,2005,649,2118 size=700x378
2026-12-03 15:25:58 UTC  CROP  P24 P24_c01.jpg scan_box=260,2190,391,2258 size=700x363
2026-12-03 15:27:22 UTC  READINGS  places=8 letters=8 seen_sha256=fab8009606ab5100519cbc086ad21a79c4eda71f8cfefb0a7386ef53063dce6a
2026-12-03 15:29:54 UTC  APPLY  places=8 changed=7 page_sha256=b3b2cd2332a3d2fd410951a0c7e318ade2ccf61c8ed6fbae7bf24b070bcdaff0 answers_sha256=cbcf6629770e3d111b57d32385cae365b84739121a46e121c32b8f954adb7fea unknown_commands=0
2026-12-03 15:29:54 UTC  DONE  all conditions hold
```
