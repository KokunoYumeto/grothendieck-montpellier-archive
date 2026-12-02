# How the run worked: Q121_03_121_034

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q121_03_121_034

Page: cote 121, scan 34. Written by tools/done.py from out/progress.log, 2026-12-02 13:25:52 UTC.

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
| a letter | 6 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:13:19 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=21
2026-12-02 13:15:22 UTC  CROP  P01 P01_c01.jpg scan_box=1391,211,1664,282 size=700x182
2026-12-02 13:15:23 UTC  CROP  P05 P05_c01.jpg scan_box=1336,434,1412,510 size=700x700
2026-12-02 13:15:23 UTC  CROP  P06 P06_c01.jpg scan_box=1416,435,1622,525 size=700x306
2026-12-02 13:15:23 UTC  CROP  P09 P09_c01.jpg scan_box=686,704,883,768 size=700x227
2026-12-02 13:15:23 UTC  CROP  P10 P10_c01.jpg scan_box=1244,821,1504,901 size=700x215
2026-12-02 13:15:23 UTC  CROP  P11 P11_c01.jpg scan_box=1407,911,1605,1004 size=700x329
2026-12-02 13:15:24 UTC  CROP  P12 P12_c01.jpg scan_box=651,998,1224,1089 size=700x111
2026-12-02 13:15:24 UTC  CROP  P15 P15_c01.jpg scan_box=231,1235,698,1359 size=700x186
2026-12-02 13:15:24 UTC  CROP  P16 P16_c01.jpg scan_box=715,1249,989,1359 size=700x281
2026-12-02 13:15:24 UTC  CROP  P16 P16_c02.jpg scan_box=1073,1268,1169,1355 size=700x634
2026-12-02 13:15:24 UTC  CROP  P17 P17_c01.jpg scan_box=870,1462,1217,1557 size=700x192
2026-12-02 13:15:25 UTC  CROP  P19 P19_c01.jpg scan_box=1417,1682,1527,1750 size=700x433
2026-12-02 13:15:56 UTC  CROP  P22 P22_c01.jpg scan_box=31,1232,263,1739 size=320x700 on=page.jpg
2026-12-02 13:15:56 UTC  CROP  P22 P22_c02.jpg scan_box=31,765,263,1244 size=339x700 on=page.jpg
2026-12-02 13:18:07 UTC  CROP  P10 P10_c02.jpg scan_box=1248,839,1341,904 size=700x489
2026-12-02 13:18:58 UTC  READINGS  places=12 letters=24 seen_sha256=fb87596050b5843aebc4f98f07e26f6591b06f96ccdb402bb44248ed0b061d79
2026-12-02 13:23:51 UTC  APPLY  places=12 changed=9 page_sha256=9987f19f671da6719aee238ff49a8021e3ec707f21fab3141d0ac93ceeeecd33 answers_sha256=22569a8a7df61469f51a8644442be311c32bef8cf2a34e82899d358699386138 unknown_commands=0
2026-12-02 13:23:52 UTC  DONE  all conditions hold
2026-12-02 13:25:05 UTC  APPLY  places=12 changed=9 page_sha256=9987f19f671da6719aee238ff49a8021e3ec707f21fab3141d0ac93ceeeecd33 answers_sha256=238bd6b3bfebbd57e82335f82df980c08d38fc6851a1928e210f6572dcc5a8a4 unknown_commands=0
2026-12-02 13:25:05 UTC  DONE  all conditions hold
2026-12-02 13:25:52 UTC  DONE  all conditions hold
```
