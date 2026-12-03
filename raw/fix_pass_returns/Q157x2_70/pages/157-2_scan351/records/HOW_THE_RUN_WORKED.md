# How the run worked: Q157x2_70_157-2_351

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_70_157-2_351

Page: cote 157-2, scan 351. Written by tools/done.py from out/progress.log, 2026-12-03 15:34:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:29:55 UTC  PLACES  places=8 pictures=3 his=0 placed_by_map=17
2026-12-03 15:30:27 UTC  CROP  P01 P01_c01.jpg scan_box=652,18,750,93 size=700x536
2026-12-03 15:30:27 UTC  CROP  P02 P02_c01.jpg scan_box=432,197,764,299 size=700x215
2026-12-03 15:30:28 UTC  CROP  P03 P03_c01.jpg scan_box=833,608,1590,734 size=700x117
2026-12-03 15:30:28 UTC  CROP  P03 P03_c02.jpg scan_box=497,1003,874,1083 size=700x149
2026-12-03 15:30:28 UTC  CROP  P04 P04_c01.jpg scan_box=889,1394,1556,1541 size=700x154
2026-12-03 15:30:28 UTC  CROP  P05 P05_c01.jpg scan_box=951,1584,1111,1669 size=700x372
2026-12-03 15:30:29 UTC  CROP  P07 P07_c01.jpg scan_box=595,1799,906,1879 size=700x180
2026-12-03 15:30:29 UTC  CROP  P14 P14_c01.jpg scan_box=315,2224,653,2304 size=700x166
2026-12-03 15:30:29 UTC  CROP  P17 P17_c01.jpg scan_box=1222,2226,1566,2320 size=700x191
2026-12-03 15:31:46 UTC  READINGS  places=8 letters=8 seen_sha256=0ceed757c01db848a5a1cbbdf76d6c933669a1e83e570e1035ec1eb55b8c3153
2026-12-03 15:33:12 UTC  CROP  X01 X01_c01.jpg scan_box=1097,1520,1199,1598 size=700x535 on=G03
2026-12-03 15:33:13 UTC  CROP  X02 X02_c01.jpg scan_box=1430,1618,1526,1704 size=700x627 on=G03
2026-12-03 15:33:13 UTC  CROP  X03 X03_c01.jpg scan_box=313,2187,450,2260 size=700x373 on=G03
2026-12-03 15:34:42 UTC  APPLY  places=8 changed=8 page_sha256=0e8f9c7e7b665d935721510a851515a7e84912dfbee1849edf95f334c77929bc answers_sha256=a80481aa436f849b709dcbec487af7212d2077a3f3f4d2ee8df9711023fffc61 unknown_commands=0
2026-12-03 15:34:42 UTC  DONE  all conditions hold
```
