# How the run worked: Q157x2_36_157-2_182

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_36_157-2_182

Page: cote 157-2, scan 182. Written by tools/done.py from out/progress.log, 2026-12-03 16:03:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:51:30 UTC  PLACES  places=7 pictures=5 his=0 placed_by_map=22
2026-12-03 15:52:53 UTC  CROP  P01 P01_c01.jpg scan_box=1221,159,1352,235 size=700x406
2026-12-03 15:52:53 UTC  CROP  P07 P07_c01.jpg scan_box=1091,630,1191,706 size=700x532
2026-12-03 15:52:54 UTC  CROP  P12 P12_c01.jpg scan_box=243,1122,539,1229 size=700x253
2026-12-03 15:52:54 UTC  CROP  P13 P13_c01.jpg scan_box=642,1260,899,1365 size=700x286
2026-12-03 15:52:54 UTC  CROP  P14 P14_c01.jpg scan_box=1028,1260,1243,1356 size=700x313
2026-12-03 15:52:54 UTC  CROP  P19 P19_c01.jpg scan_box=1306,1619,1567,1723 size=700x279
2026-12-03 15:52:55 UTC  CROP  P22 P22_c01.jpg scan_box=1283,2202,1544,2300 size=700x263
2026-12-03 15:55:56 UTC  READINGS  places=7 letters=7 seen_sha256=8b7d19eaa546b1a3314d2c733e0ce853045f5d9964bfdbb67339620f3b1bde55
2026-12-03 15:58:53 UTC  CROP  X01 X01_c01.jpg scan_box=1352,1640,1424,1719 size=638x700 on=G04
2026-12-03 15:58:53 UTC  CROP  X02 X02_c01.jpg scan_box=1485,985,1661,1093 size=700x430 on=G03
2026-12-03 16:02:38 UTC  APPLY  places=7 changed=7 page_sha256=9739a29a744ba4033e12476f7e0487738a3140a0e148c646514a8c94c5cff384 answers_sha256=71f8f828ef29fff6579b2945d4fd4acf1646f1d65b3482c6468d2c8099fbfae1 unknown_commands=0
2026-12-03 16:02:38 UTC  DONE  all conditions hold
2026-12-03 16:03:13 UTC  DONE  all conditions hold
```
