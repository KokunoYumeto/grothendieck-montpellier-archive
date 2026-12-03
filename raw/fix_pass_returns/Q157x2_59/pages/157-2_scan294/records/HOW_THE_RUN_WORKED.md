# How the run worked: Q157x2_59_157-2_294

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_59_157-2_294

Page: cote 157-2, scan 294. Written by tools/done.py from out/progress.log, 2026-12-03 15:37:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:32:40 UTC  PLACES  places=9 pictures=5 his=0 placed_by_map=22
2026-12-03 15:33:33 UTC  CROP  P01 P01_c01.jpg scan_box=1000,202,1542,287 size=700x110
2026-12-03 15:33:34 UTC  CROP  P02 P02_c01.jpg scan_box=290,454,785,689 size=700x332 on=page.jpg
2026-12-03 15:33:34 UTC  CROP  P06 P06_c01.jpg scan_box=652,874,1368,974 size=700x98
2026-12-03 15:33:35 UTC  CROP  P10 P10_c01.jpg scan_box=834,1192,1140,1267 size=700x172
2026-12-03 15:33:36 UTC  CROP  P11 P11_c01.jpg scan_box=247,1310,442,1400 size=700x323
2026-12-03 15:33:36 UTC  CROP  P13 P13_c01.jpg scan_box=590,1593,1134,1693 size=700x129
2026-12-03 15:33:37 UTC  CROP  P15 P15_c01.jpg scan_box=698,1799,813,1870 size=700x432
2026-12-03 15:33:37 UTC  CROP  P18 P18_c01.jpg scan_box=619,2099,1158,2219 size=700x156
2026-12-03 15:33:38 UTC  CROP  P20 P20_c01.jpg scan_box=661,2235,964,2313 size=700x180
2026-12-03 15:34:47 UTC  READINGS  places=9 letters=9 seen_sha256=1922a92428c25cdea95f53b7eb46f35105ebae198915957e582662c19147e0ac
2026-12-03 15:36:11 UTC  CROP  P02 P02_c02.jpg scan_box=290,585,426,693 size=700x556 on=page.jpg
2026-12-03 15:36:12 UTC  CROP  P10 P10_c02.jpg scan_box=1023,1199,1178,1274 size=700x339
2026-12-03 15:37:17 UTC  APPLY  places=9 changed=6 page_sha256=e9aa4353951477ee90b2c535993146139f7b10acf060c2c758c4bb973b2c5aaa answers_sha256=8d50b515e4c367d40a7bef560d0e8730a6c8c6515ece00329ab91c98f7e5a142 unknown_commands=0
2026-12-03 15:37:17 UTC  DONE  all conditions hold
```
