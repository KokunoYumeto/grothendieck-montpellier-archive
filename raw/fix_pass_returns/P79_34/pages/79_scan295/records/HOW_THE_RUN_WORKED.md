# How the run worked: P79_34_79_295

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_34_79_295

Page: cote 79, scan 295. Written by tools/done.py from out/progress.log, 2026-12-02 08:16:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:00:39 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=10
2026-12-02 08:02:20 UTC  CROP  P01 P01_c01.jpg scan_box=577,97,836,255 size=700x427
2026-12-02 08:02:20 UTC  CROP  P01 P01_c02.jpg scan_box=407,257,799,410 size=700x273
2026-12-02 08:02:20 UTC  CROP  P02 P02_c01.jpg scan_box=373,427,668,540 size=700x268
2026-12-02 08:02:20 UTC  CROP  P04 P04_c01.jpg scan_box=247,753,771,935 size=700x243
2026-12-02 08:02:21 UTC  CROP  P04 P04_c02.jpg scan_box=551,838,913,1067 size=700x443
2026-12-02 08:02:21 UTC  CROP  P05 P05_c01.jpg scan_box=1082,1048,1457,1240 size=700x358 on=page.jpg
2026-12-02 08:02:21 UTC  CROP  P06 P06_c01.jpg scan_box=320,1333,663,1458 size=700x255
2026-12-02 08:02:21 UTC  CROP  P06 P06_c02.jpg scan_box=820,1313,1229,1448 size=700x231
2026-12-02 08:02:21 UTC  CROP  P07 P07_c01.jpg scan_box=600,1532,1100,1694 size=700x227
2026-12-02 08:02:21 UTC  CROP  P07 P07_c02.jpg scan_box=1225,1527,1633,1775 size=700x425 on=page.jpg
2026-12-02 08:02:22 UTC  CROP  P08 P08_c01.jpg scan_box=496,1763,737,1975 size=700x616
2026-12-02 08:02:22 UTC  CROP  P08 P08_c02.jpg scan_box=687,1858,1200,2096 size=700x325
2026-12-02 08:02:22 UTC  CROP  P08 P08_c03.jpg scan_box=686,2090,1091,2189 size=700x171
2026-12-02 08:02:22 UTC  CROP  P10 P10_c01.jpg scan_box=1271,2149,1610,2324 size=700x361
2026-12-02 08:04:06 UTC  READINGS  places=8 letters=16 seen_sha256=8ce5aa28b7f8e708621567bc64f387df32cff69956753ebd782c6575a577a168
2026-12-02 08:05:13 UTC  CROP  P08 P08_c04.jpg scan_box=846,1764,923,1855 size=592x700
2026-12-02 08:07:42 UTC  APPLY  places=8 changed=6 page_sha256=8330bba29c1478e56198ffd61c8b7cd0ed230ca0e15726bcc091089f2319f2bf answers_sha256=586c4465aa2064d76441ede4c9e985dc2f49ef1183db6e29189451fc757c0cc5 unknown_commands=0
2026-12-02 08:07:42 UTC  DONE  all conditions hold
2026-12-02 08:15:47 UTC  DONE  all conditions hold
2026-12-02 08:16:20 UTC  DONE  all conditions hold
```
