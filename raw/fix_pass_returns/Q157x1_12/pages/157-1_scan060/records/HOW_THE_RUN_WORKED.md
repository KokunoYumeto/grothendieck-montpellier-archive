# How the run worked: Q157x1_12_157-1_060

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_12_157-1_060

Page: cote 157-1, scan 60. Written by tools/done.py from out/progress.log, 2026-12-03 16:01:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 2 |
| low | 4 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:39:15 UTC  PLACES  places=12 pictures=6 his=0 placed_by_map=22
2026-12-03 15:40:38 UTC  CROP  P01 P01_c01.jpg scan_box=214,149,575,298 size=700x289
2026-12-03 15:40:38 UTC  CROP  P02 P02_c01.jpg scan_box=582,235,871,315 size=700x194
2026-12-03 15:40:38 UTC  CROP  P04 P04_c01.jpg scan_box=532,540,776,626 size=700x247
2026-12-03 15:40:38 UTC  CROP  P06 P06_c01.jpg scan_box=584,812,898,910 size=700x218
2026-12-03 15:40:39 UTC  CROP  P09 P09_c01.jpg scan_box=535,944,656,1027 size=700x480
2026-12-03 15:40:39 UTC  CROP  P10 P10_c01.jpg scan_box=877,1004,1361,1118 size=700x165
2026-12-03 15:40:39 UTC  CROP  P10 P10_c02.jpg scan_box=1300,973,1680,1101 size=700x236 on=page.jpg
2026-12-03 15:40:39 UTC  CROP  P13 P13_c01.jpg scan_box=557,1422,1100,1528 size=700x137
2026-12-03 15:40:40 UTC  CROP  P15 P15_c01.jpg scan_box=815,1507,1124,1613 size=700x240
2026-12-03 15:40:40 UTC  CROP  P16 P16_c01.jpg scan_box=565,1706,1094,1889 size=700x242
2026-12-03 15:40:40 UTC  CROP  P17 P17_c01.jpg scan_box=553,2020,644,2095 size=700x577
2026-12-03 15:40:40 UTC  CROP  P18 P18_c01.jpg scan_box=761,1999,857,2108 size=617x700
2026-12-03 15:40:41 UTC  CROP  P22 P22_c01.jpg scan_box=1388,2210,1547,2316 size=700x467
2026-12-03 15:40:41 UTC  CROP  X01 X01_c01.jpg scan_box=859,929,1028,1007 size=700x323 on=G02
2026-12-03 15:40:41 UTC  CROP  X02 X02_c01.jpg scan_box=143,1170,313,1353 size=650x700 on=G03
2026-12-03 15:42:33 UTC  READINGS  places=12 letters=12 seen_sha256=9cfa2038862647f24f5fd518cbe5e87af9816ed5cbbca98082125700e30996b9
2026-12-03 15:48:01 UTC  APPLY  places=12 changed=10 page_sha256=14479c62a43ad8e8abb41a87160fcbd8a4ba729510fd0232e227d202b970946f answers_sha256=dd1a9ac6caf5a5d6a69425bc7afc4acf5abdd66be6cfdb3b89f1999bc303795a unknown_commands=0
2026-12-03 15:48:01 UTC  DONE  all conditions hold
2026-12-03 15:58:43 UTC  APPLY  places=12 changed=10 page_sha256=14479c62a43ad8e8abb41a87160fcbd8a4ba729510fd0232e227d202b970946f answers_sha256=dd1a9ac6caf5a5d6a69425bc7afc4acf5abdd66be6cfdb3b89f1999bc303795a unknown_commands=0
2026-12-03 15:58:43 UTC  DONE  all conditions hold
2026-12-03 16:01:19 UTC  DONE  all conditions hold
```
