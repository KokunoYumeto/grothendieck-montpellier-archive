# How the run worked: Q157x3_18_157-3_087

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_18_157-3_087

Page: cote 157-3, scan 87. Written by tools/done.py from out/progress.log, 2026-12-03 17:20:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:56:40 UTC  PLACES  places=7 pictures=4 his=0 placed_by_map=22
2026-12-03 16:57:22 UTC  CROP  P01 P01_c01.jpg scan_box=557,144,795,267 size=700x362
2026-12-03 16:57:22 UTC  CROP  P01 P01_c02.jpg scan_box=798,138,1114,252 size=700x253
2026-12-03 16:57:23 UTC  CROP  P03 P03_c01.jpg scan_box=965,276,1225,342 size=700x178
2026-12-03 16:57:23 UTC  CROP  P08 P08_c01.jpg scan_box=681,642,1225,731 size=700x115
2026-12-03 16:57:24 UTC  CROP  P11 P11_c01.jpg scan_box=277,1018,396,1078 size=700x353
2026-12-03 16:57:24 UTC  CROP  P12 P12_c01.jpg scan_box=704,955,878,1024 size=700x278
2026-12-03 16:57:25 UTC  CROP  P18 P18_c01.jpg scan_box=460,2075,553,2132 size=700x429
2026-12-03 16:57:25 UTC  CROP  P20 P20_c01.jpg scan_box=1335,2068,1560,2184 size=700x361
2026-12-03 16:57:26 UTC  CROP  X01 X01_c01.jpg scan_box=997,1239,1285,1339 size=700x243 on=G03
2026-12-03 16:57:26 UTC  CROP  X02 X02_c01.jpg scan_box=735,1952,957,2031 size=700x249 on=G04
2026-12-03 16:58:04 UTC  READINGS  places=7 letters=7 seen_sha256=2b82ac0fe76211ae79e12aca6861fbc4e50ba453108cf9bef4616c2dc27f478c
2026-12-03 16:59:35 UTC  APPLY  places=7 changed=7 page_sha256=3d65969969fcf47d07172349da2aba540f00276f5aa1168d26fc41880da35697 answers_sha256=e8b21bb6b5b74189e204e1a48145aa5ea8ee2d0227213201c8d6404d0286e958 unknown_commands=0
2026-12-03 16:59:36 UTC  DONE  all conditions hold
2026-12-03 17:20:16 UTC  DONE  all conditions hold
```
