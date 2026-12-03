# How the run worked: Q134x2_14_134-2_018

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_14_134-2_018

Page: cote 134-2, scan 18. Written by tools/done.py from out/progress.log, 2026-12-03 08:25:01 UTC.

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
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:12:09 UTC  PLACES  places=8 pictures=10 his=0 placed_by_map=26
2026-12-03 08:13:11 UTC  CROP  P01 P01_c01.jpg scan_box=1618,141,1686,207 size=700x679
2026-12-03 08:13:11 UTC  CROP  P02 P02_c01.jpg scan_box=341,248,486,301 size=700x256
2026-12-03 08:13:11 UTC  CROP  P08 P08_c01.jpg scan_box=1275,879,1382,942 size=700x412
2026-12-03 08:13:11 UTC  CROP  P12 P12_c01.jpg scan_box=484,1160,821,1224 size=700x133
2026-12-03 08:13:11 UTC  CROP  P12 P12_c02.jpg scan_box=913,1157,1124,1229 size=700x239
2026-12-03 08:13:11 UTC  CROP  P17 P17_c01.jpg scan_box=1510,1262,1674,1322 size=700x256
2026-12-03 08:13:12 UTC  CROP  P23 P23_c01.jpg scan_box=372,1913,667,1988 size=700x178
2026-12-03 08:13:12 UTC  CROP  P23 P23_c02.jpg scan_box=762,1905,1072,2004 size=700x224
2026-12-03 08:13:12 UTC  CROP  P24 P24_c01.jpg scan_box=307,1964,730,2074 size=700x182
2026-12-03 08:13:12 UTC  CROP  P25 P25_c01.jpg scan_box=563,2095,841,2180 size=700x214
2026-12-03 08:13:12 UTC  CROP  P25 P25_c02.jpg scan_box=913,2088,1226,2190 size=700x228
2026-12-03 08:13:13 UTC  CROP  P26 P26_c01.jpg scan_box=1086,2183,1222,2251 size=700x350 on=G10
2026-12-03 08:14:22 UTC  READINGS  places=8 letters=8 seen_sha256=df969814852ef9d9a55dae51fda22c36afd8053e83c1f2bc276216b70e22156f
2026-12-03 08:16:26 UTC  APPLY  places=8 changed=7 page_sha256=956e8a8d59304994da74ef061997276085844266a94ecefae3171f501918bb51 answers_sha256=13c0a77bc5996af925863370695ee3d22b1bdf7032e80780c55630d038971ea5 unknown_commands=0
2026-12-03 08:16:26 UTC  DONE  all conditions hold
2026-12-03 08:25:01 UTC  DONE  all conditions hold
```
