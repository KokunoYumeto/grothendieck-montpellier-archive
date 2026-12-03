# How the run worked: Q157x3_23_157-3_112

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_23_157-3_112

Page: cote 157-3, scan 112. Written by tools/done.py from out/progress.log, 2026-12-03 17:18:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:56:51 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=16
2026-12-03 16:57:38 UTC  CROP  P03 P03_c01.jpg scan_box=1062,658,1300,798 size=700x412
2026-12-03 16:57:39 UTC  CROP  P04 P04_c01.jpg scan_box=184,825,281,911 size=700x621
2026-12-03 16:57:39 UTC  CROP  P05 P05_c01.jpg scan_box=407,759,817,885 size=700x215
2026-12-03 16:57:39 UTC  CROP  P09 P09_c01.jpg scan_box=1055,1420,1331,1526 size=700x269
2026-12-03 16:57:39 UTC  CROP  P10 P10_c01.jpg scan_box=473,1715,713,1787 size=700x210 on=G04
2026-12-03 16:57:40 UTC  CROP  P11 P11_c01.jpg scan_box=241,1771,588,1839 size=700x137
2026-12-03 16:57:40 UTC  CROP  P13 P13_c01.jpg scan_box=241,1914,479,2017 size=700x303
2026-12-03 16:57:40 UTC  CROP  P14 P14_c01.jpg scan_box=344,1994,488,2047 size=700x258
2026-12-03 16:57:40 UTC  CROP  P16 P16_c01.jpg scan_box=688,2162,766,2242 size=682x700
2026-12-03 16:58:16 UTC  CROP  X01 X01_c01.jpg scan_box=1046,1899,1142,1948 size=700x357 on=G04
2026-12-03 16:58:56 UTC  READINGS  places=8 letters=8 seen_sha256=22aa4f9b4b838fca8f939c31db44a74a4b05e857e24ede33e7aa413dabdd580f
2026-12-03 17:00:31 UTC  APPLY-STOPPED  out/extra.tsv, row 1: decided_by is empty or the confidence is not high, medium or low.
2026-12-03 17:00:49 UTC  APPLY  places=8 changed=5 page_sha256=6c3b96f02bae2c6b495ac4d8bd30c68a53da5d5a9330c63604a4fe9ac7de6fb1 answers_sha256=33074d596e752c7e039e2606c29276462af6708e748972e49f7c57255cb81ec0 unknown_commands=0
2026-12-03 17:00:49 UTC  DONE  all conditions hold
2026-12-03 17:18:00 UTC  DONE  all conditions hold
```
