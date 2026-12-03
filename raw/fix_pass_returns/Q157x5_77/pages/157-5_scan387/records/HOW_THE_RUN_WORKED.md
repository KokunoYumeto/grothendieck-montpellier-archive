# How the run worked: Q157x5_77_157-5_387

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_77_157-5_387

Page: cote 157-5, scan 387. Written by tools/done.py from out/progress.log, 2026-12-03 20:18:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 4 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:14:48 UTC  PLACES  places=12 pictures=3 his=0 placed_by_map=29
2026-12-03 20:15:01 UTC  CROP  P01 P01_c01.jpg scan_box=170,108,591,198 size=700x150
2026-12-03 20:15:01 UTC  CROP  P05 P05_c01.jpg scan_box=422,394,613,477 size=700x304
2026-12-03 20:15:01 UTC  CROP  P07 P07_c01.jpg scan_box=353,617,516,719 size=700x438
2026-12-03 20:15:01 UTC  CROP  P08 P08_c01.jpg scan_box=828,876,1161,1004 size=700x269 on=M01
2026-12-03 20:15:02 UTC  CROP  P10 P10_c01.jpg scan_box=283,1154,601,1281 size=700x280 on=G02
2026-12-03 20:15:02 UTC  CROP  P12 P12_c01.jpg scan_box=1197,1012,1546,1162 size=700x301 on=G02
2026-12-03 20:15:02 UTC  CROP  P14 P14_c01.jpg scan_box=560,1118,937,1252 size=700x249 on=G02
2026-12-03 20:15:02 UTC  CROP  P15 P15_c01.jpg scan_box=929,1055,1376,1213 size=700x247 on=M01
2026-12-03 20:15:02 UTC  CROP  P18 P18_c01.jpg scan_box=553,1255,751,1377 size=700x431 on=G02
2026-12-03 20:15:02 UTC  CROP  P19 P19_c01.jpg scan_box=1090,1122,1610,1319 size=700x265 on=G02
2026-12-03 20:15:02 UTC  CROP  P24 P24_c01.jpg scan_box=615,1623,1037,1744 size=700x201
2026-12-03 20:15:02 UTC  CROP  P28 P28_c01.jpg scan_box=880,1784,1273,1961 size=700x315
2026-12-03 20:15:02 UTC  CROP  P29 P29_c01.jpg scan_box=307,1948,955,2146 size=700x214
2026-12-03 20:15:03 UTC  CROP  P30 P30_c01.jpg scan_box=28,1311,296,1607 size=634x700 on=page.jpg
2026-12-03 20:15:19 UTC  READINGS  places=12 letters=12 seen_sha256=b48a141d74096e54ac232565fbe5ece4374f98528c8c9e9d6bf4c8282c357eee
2026-12-03 20:16:03 UTC  APPLY  places=12 changed=9 page_sha256=122f4e423c16f370a5c05ed92a94670f46c23a0288ca9ab3b5e6d50c41c62652 answers_sha256=31ddbb575b562c7c553bc5eee18418ae87d33e8a84eb5f369dc4505ef2e091fb unknown_commands=0
2026-12-03 20:16:03 UTC  DONE  all conditions hold
2026-12-03 20:18:02 UTC  DONE  all conditions hold
```
