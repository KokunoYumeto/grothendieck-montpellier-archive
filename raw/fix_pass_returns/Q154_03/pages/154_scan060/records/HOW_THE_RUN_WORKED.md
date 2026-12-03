# How the run worked: Q154_03_154_060

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q154_03_154_060

Page: cote 154, scan 60. Written by tools/done.py from out/progress.log, 2026-12-03 09:01:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SKELETON | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:48:05 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=11
2026-12-03 08:54:41 UTC  CROP  P01 P01_c01.jpg scan_box=1062,235,1389,322 size=700x186 on=G01
2026-12-03 08:54:41 UTC  CROP  P02 P02_c01.jpg scan_box=178,331,339,418 size=700x378 on=G01
2026-12-03 08:54:42 UTC  CROP  P03 P03_c01.jpg scan_box=781,315,966,402 size=700x329 on=G01
2026-12-03 08:54:42 UTC  CROP  P04 P04_c01.jpg scan_box=536,372,1238,500 size=700x128 on=G02
2026-12-03 08:54:42 UTC  CROP  P05 P05_c01.jpg scan_box=198,627,1343,828 size=700x123 on=G02
2026-12-03 08:54:42 UTC  CROP  P05 P05_c02.jpg scan_box=1026,1021,1326,1111 size=700x210 on=G03
2026-12-03 08:54:42 UTC  CROP  P06 P06_c01.jpg scan_box=2160,484,2932,762 size=700x252 on=G02
2026-12-03 08:54:42 UTC  CROP  P07 P07_c01.jpg scan_box=2106,1412,2377,1526 size=700x294 on=G03
2026-12-03 08:54:43 UTC  CROP  P08 P08_c01.jpg scan_box=1751,1613,2267,1715 size=700x138 on=G04
2026-12-03 08:54:43 UTC  CROP  P09 P09_c01.jpg scan_box=2294,1554,2701,1698 size=700x248 on=G04
2026-12-03 08:54:43 UTC  CROP  P10 P10_c01.jpg scan_box=2240,1685,2935,1802 size=700x118 on=G04
2026-12-03 08:54:43 UTC  CROP  P12 P12_c01.jpg scan_box=1935,1838,2346,2056 size=700x371 on=G04
2026-12-03 08:55:26 UTC  CROP  P05 P05_c03.jpg scan_box=1371,990,1492,1067 size=700x445 on=G02
2026-12-03 08:55:26 UTC  CROP  P06 P06_c02.jpg scan_box=2348,1010,2664,1121 size=700x246 on=G03
2026-12-03 08:56:32 UTC  READINGS  places=11 letters=21 seen_sha256=1a2d95fef3cbcf2fcaf5b8b1f8deaccae20e770cb02edfb4e509b39202fe43c5
2026-12-03 08:59:03 UTC  APPLY  places=11 changed=9 page_sha256=648e51169a79ef8f7e37c36bbd23b79874d93ffe229608ad0d68b90dc5e6d953 answers_sha256=27a8b15480ad455dc57d32310c9e335513db135376b4f3ed78876142ad0d5edd unknown_commands=0
2026-12-03 08:59:03 UTC  DONE  all conditions hold
2026-12-03 09:01:26 UTC  DONE  all conditions hold
```
