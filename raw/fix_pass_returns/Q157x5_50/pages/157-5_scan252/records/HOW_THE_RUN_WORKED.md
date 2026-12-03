# How the run worked: Q157x5_50_157-5_252

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_50_157-5_252

Page: cote 157-5, scan 252. Written by tools/done.py from out/progress.log, 2026-12-03 15:32:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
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
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 3 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:27:21 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=27
2026-12-03 15:28:17 UTC  CROP  P01 P01_c01.jpg scan_box=470,183,708,270 size=700x256
2026-12-03 15:28:17 UTC  CROP  P13 P13_c01.jpg scan_box=532,1242,613,1328 size=659x700
2026-12-03 15:28:18 UTC  CROP  P14 P14_c01.jpg scan_box=611,1330,802,1422 size=700x337
2026-12-03 15:28:19 UTC  CROP  P15 P15_c01.jpg scan_box=474,1373,842,1484 size=700x211
2026-12-03 15:28:20 UTC  CROP  P19 P19_c01.jpg scan_box=736,1958,901,2054 size=700x407
2026-12-03 15:28:21 UTC  CROP  P21 P21_c01.jpg scan_box=1444,1883,1669,1977 size=700x292
2026-12-03 15:28:21 UTC  CROP  P22 P22_c01.jpg scan_box=244,2073,446,2158 size=700x295 on=G05
2026-12-03 15:28:22 UTC  CROP  P23 P23_c01.jpg scan_box=247,2110,813,2249 size=700x172 on=G05
2026-12-03 15:28:23 UTC  CROP  P24 P24_c01.jpg scan_box=1430,2007,1583,2079 size=700x329 on=G05
2026-12-03 15:28:23 UTC  CROP  P27 P27_c01.jpg scan_box=946,2170,1412,2277 size=700x161
2026-12-03 15:28:24 UTC  CROP  P27 P27_c02.jpg scan_box=1395,2159,1622,2245 size=700x265
2026-12-03 15:28:24 UTC  CROP  P28 P28_c01.jpg scan_box=23,1316,271,1613 size=585x700 on=G03
2026-12-03 15:29:36 UTC  READINGS  places=11 letters=11 seen_sha256=aca96863b759fcc0987c16b8e878c227577c292a0bde0d8a0eea7084bd303639
2026-12-03 15:32:51 UTC  APPLY  places=11 changed=9 page_sha256=b6431946f3a67b1765e564ea70f8abc877f605bc4c6af5ed380df39c651e1ca4 answers_sha256=3d2399a837282b8774b70e953785d6e6ebf1a3ab686544521ad79d616916e5fe unknown_commands=0
2026-12-03 15:32:52 UTC  DONE  all conditions hold
```
