# How the run worked: Q157x5_63_157-5_319

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_63_157-5_319

Page: cote 157-5, scan 319. Written by tools/done.py from out/progress.log, 2026-12-03 15:39:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:32:45 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=25
2026-12-03 15:33:30 UTC  CROP  P01 P01_c01.jpg scan_box=1265,83,1558,179 size=700x229
2026-12-03 15:33:30 UTC  CROP  P03 P03_c01.jpg scan_box=722,157,953,246 size=700x270
2026-12-03 15:33:31 UTC  CROP  P06 P06_c01.jpg scan_box=764,332,917,416 size=700x384
2026-12-03 15:33:31 UTC  CROP  P12 P12_c01.jpg scan_box=412,824,595,902 size=700x298
2026-12-03 15:33:31 UTC  CROP  P14 P14_c01.jpg scan_box=767,999,886,1094 size=700x559
2026-12-03 15:33:32 UTC  CROP  P15 P15_c01.jpg scan_box=1303,898,1510,1040 size=700x480
2026-12-03 15:33:32 UTC  CROP  P22 P22_c01.jpg scan_box=888,1480,1071,1579 size=700x379
2026-12-03 15:33:32 UTC  CROP  P25 P25_c01.jpg scan_box=1239,1922,1541,2035 size=700x262
2026-12-03 15:33:33 UTC  CROP  X01 X01_c01.jpg scan_box=552,82,735,155 size=700x279 on=G01
2026-12-03 15:33:33 UTC  CROP  X02 X02_c01.jpg scan_box=260,1462,393,1527 size=700x342 on=G03
2026-12-03 15:35:04 UTC  READINGS  places=8 letters=8 seen_sha256=700d2092ec095bbf1c3b88bf6192a31757a9d7f6800727d896ad4f9f25a2d63b
2026-12-03 15:36:33 UTC  CROP  X03 X03_c01.jpg scan_box=1041,1167,1275,1263 size=700x287 on=G03
2026-12-03 15:38:56 UTC  APPLY  places=8 changed=9 page_sha256=c13fb247056498378290b7d47ed8c56e24edd7b81cea284e5a97b8d5d38f9793 answers_sha256=3a3d0bfb4dd9815ab7ce63212f9bece7bfc56936ab233ef55fc5ee4c5d870176 unknown_commands=0
2026-12-03 15:38:56 UTC  DONE  all conditions hold
2026-12-03 15:39:28 UTC  DONE  all conditions hold
```
