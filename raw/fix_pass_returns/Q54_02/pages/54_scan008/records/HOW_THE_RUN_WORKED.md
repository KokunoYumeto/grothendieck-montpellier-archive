# How the run worked: Q54_02_54_008

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q54_02_54_008

Page: cote 54, scan 8. Written by tools/done.py from out/progress.log, 2026-12-03 17:16:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| mine | 15 |

| decided by | places |
|---|---|
| PAGE | 4 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 15 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 18 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:07:16 UTC  PLACES  places=15 pictures=6 his=0 placed_by_map=30
2026-12-03 17:10:24 UTC  CROP  P01 P01_c01.jpg scan_box=70,1775,325,1890 size=700x316 on=G06
2026-12-03 17:10:24 UTC  CROP  P01 P01_c02.jpg scan_box=153,1775,244,1830 size=700x423 on=G06
2026-12-03 17:10:25 UTC  CROP  P11 P11_c01.jpg scan_box=826,1048,878,1114 size=552x700 on=G04
2026-12-03 17:10:25 UTC  CROP  P12 P12_c01.jpg scan_box=229,1046,349,1115 size=700x402 on=G04
2026-12-03 17:10:25 UTC  CROP  P13 P13_c01.jpg scan_box=95,1044,149,1109 size=582x700 on=G04
2026-12-03 17:10:25 UTC  CROP  P14 P14_c01.jpg scan_box=1008,984,1059,1044 size=595x700 on=G04
2026-12-03 17:10:25 UTC  CROP  P15 P15_c01.jpg scan_box=510,983,631,1047 size=700x370 on=G04
2026-12-03 17:10:26 UTC  CROP  P16 P16_c01.jpg scan_box=1027,917,1142,971 size=700x329 on=G03
2026-12-03 17:10:26 UTC  CROP  P17 P17_c01.jpg scan_box=294,914,418,971 size=700x322 on=G03
2026-12-03 17:10:26 UTC  CROP  P19 P19_c01.jpg scan_box=1256,719,1382,791 size=700x400 on=G02
2026-12-03 17:10:26 UTC  CROP  P20 P20_c01.jpg scan_box=1160,650,1214,714 size=591x700 on=G02
2026-12-03 17:10:27 UTC  CROP  P21 P21_c01.jpg scan_box=581,645,669,715 size=700x557 on=G02
2026-12-03 17:10:27 UTC  CROP  P21 P21_c02.jpg scan_box=332,613,588,737 size=700x339 on=G02
2026-12-03 17:10:27 UTC  CROP  P25 P25_c01.jpg scan_box=1047,431,1171,503 size=700x406 on=G02
2026-12-03 17:10:27 UTC  CROP  P26 P26_c01.jpg scan_box=913,430,968,496 size=583x700 on=G02
2026-12-03 17:10:27 UTC  CROP  P29 P29_c01.jpg scan_box=289,291,554,367 size=700x201 on=G01
2026-12-03 17:10:28 UTC  CROP  P30 P30_c01.jpg scan_box=321,204,473,310 size=700x488 on=page.jpg
2026-12-03 17:11:44 UTC  READINGS  places=15 letters=15 seen_sha256=3e3deaf5c3bb8274fe35a95c83857ba6e491f45a0c7a7078b258eff8bdfcb9e1
2026-12-03 17:13:19 UTC  CROP  X01 X01_c01.jpg scan_box=789,436,853,497 size=700x667 on=G02
2026-12-03 17:13:50 UTC  CROP  X02 X02_c01.jpg scan_box=1193,368,1250,429 size=654x700 on=G02
2026-12-03 17:13:50 UTC  CROP  X03 X03_c01.jpg scan_box=1047,239,1099,294 size=662x700 on=G01
2026-12-03 17:16:31 UTC  APPLY  places=15 changed=18 page_sha256=57d3fdfc8e85f48d89c94cae44508c4247249de2fc893b3a7ef2f20b9b614045 answers_sha256=042b10d63fd89dd046ca3d44c3651933faee77068e2cedc92c67a263a812fa3e unknown_commands=0
2026-12-03 17:16:32 UTC  DONE  all conditions hold
2026-12-03 17:16:57 UTC  DONE  all conditions hold
```
