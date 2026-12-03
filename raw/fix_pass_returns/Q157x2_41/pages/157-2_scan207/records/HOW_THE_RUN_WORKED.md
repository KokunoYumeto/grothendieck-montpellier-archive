# How the run worked: Q157x2_41_157-2_207

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_41_157-2_207

Page: cote 157-2, scan 207. Written by tools/done.py from out/progress.log, 2026-12-03 18:35:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 2 |
| low | 3 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| changed, without a close-up | 1 |
| kept, on a close-up | 6 |

Changed without a close-up: X01 (none (G02 x0.82)).

## The log

```
2026-12-03 18:27:00 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=25
2026-12-03 18:28:40 UTC  CROP  P05 P05_c01.jpg scan_box=990,350,1175,439 size=700x337
2026-12-03 18:28:40 UTC  CROP  P07 P07_c01.jpg scan_box=233,447,820,564 size=700x140
2026-12-03 18:28:41 UTC  CROP  P09 P09_c01.jpg scan_box=245,629,458,745 size=700x381
2026-12-03 18:28:41 UTC  CROP  P10 P10_c01.jpg scan_box=550,661,823,767 size=700x272
2026-12-03 18:28:41 UTC  CROP  P11 P11_c01.jpg scan_box=1446,700,1556,783 size=700x528
2026-12-03 18:28:41 UTC  CROP  P15 P15_c01.jpg scan_box=234,1337,355,1416 size=700x457
2026-12-03 18:28:41 UTC  CROP  P17 P17_c01.jpg scan_box=309,1418,622,1545 size=700x284 on=G04
2026-12-03 18:28:42 UTC  CROP  P18 P18_c01.jpg scan_box=237,1710,353,1795 size=700x513
2026-12-03 18:28:42 UTC  CROP  P22 P22_c01.jpg scan_box=1269,1880,1637,2002 size=700x232
2026-12-03 18:28:42 UTC  CROP  P23 P23_c01.jpg scan_box=389,2134,692,2249 size=700x266
2026-12-03 18:28:42 UTC  CROP  P25 P25_c01.jpg scan_box=1058,2174,1652,2297 size=700x145
2026-12-03 18:28:42 UTC  CROP  P26 P26_c01.jpg scan_box=15,658,550,1133 size=700x621 on=page.jpg
2026-12-03 18:28:42 UTC  CROP  P26 P26_c02.jpg scan_box=11,885,403,1424 size=509x700 on=page.jpg
2026-12-03 18:30:38 UTC  CROP  P26 P26_c03.jpg scan_box=19,1272,263,1420 size=700x425 on=page.jpg
2026-12-03 18:31:21 UTC  READINGS  places=12 letters=12 seen_sha256=ed4ce0984eda3fd2b480c764392fde7df1114df1be7fa2eccbb7aca6e86eba7f
2026-12-03 18:33:43 UTC  CROP  P23 P23_c02.jpg scan_box=429,2171,679,2336 size=700x462
2026-12-03 18:35:34 UTC  APPLY-STOPPED  out/extra.tsv, row 1: that stretch lies inside a place of out/places.tsv; decide it in its row there.
2026-12-03 18:35:43 UTC  APPLY  places=12 changed=7 page_sha256=45d93639c1a42fdbf21bf3cbf6cf0312bad96f643eb224242b1552e03764cdc2 answers_sha256=eb167740f36712b44eaa283e4d6b80242a3f7c2168a8dfe6e05e14e3f4713dde unknown_commands=0
2026-12-03 18:35:43 UTC  DONE  all conditions hold
```
