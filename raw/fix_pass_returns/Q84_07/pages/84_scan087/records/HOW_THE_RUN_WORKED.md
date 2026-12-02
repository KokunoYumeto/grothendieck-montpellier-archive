# How the run worked: Q84_07_84_087

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q84_07_84_087

Page: cote 84, scan 87. Written by tools/done.py from out/progress.log, 2026-12-02 13:00:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 1 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 4 |
| SKELETON | 3 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 12 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:16:04 UTC  PLACES  places=15 pictures=5 his=0 placed_by_map=19
2026-12-02 12:17:37 UTC  CROP  P02 P02_c01.jpg scan_box=491,386,719,485 size=700x304
2026-12-02 12:17:37 UTC  CROP  P03 P03_c01.jpg scan_box=787,382,1005,481 size=700x318
2026-12-02 12:17:38 UTC  CROP  P07 P07_c01.jpg scan_box=1100,985,1257,1054 size=700x308
2026-12-02 12:17:38 UTC  CROP  P08 P08_c01.jpg scan_box=1539,974,1662,1040 size=700x376
2026-12-02 12:17:38 UTC  CROP  P09 P09_c01.jpg scan_box=822,1232,937,1350 size=682x700
2026-12-02 12:17:38 UTC  CROP  P10 P10_c01.jpg scan_box=978,1374,1100,1479 size=700x602
2026-12-02 12:17:38 UTC  CROP  P11 P11_c01.jpg scan_box=872,1461,1220,1553 size=700x185
2026-12-02 12:17:38 UTC  CROP  P12 P12_c01.jpg scan_box=1221,1557,1376,1639 size=700x370
2026-12-02 12:17:38 UTC  CROP  P13 P13_c01.jpg scan_box=919,1668,1008,1747 size=700x621
2026-12-02 12:17:39 UTC  CROP  P14 P14_c01.jpg scan_box=371,1728,531,1839 size=700x486
2026-12-02 12:17:39 UTC  CROP  P16 P16_c01.jpg scan_box=1061,1759,1180,1843 size=700x494
2026-12-02 12:17:39 UTC  CROP  P17 P17_c01.jpg scan_box=974,2047,1043,2149 size=474x700
2026-12-02 12:17:39 UTC  CROP  P18 P18_c01.jpg scan_box=278,2186,386,2276 size=700x583
2026-12-02 12:17:39 UTC  CROP  P19 P19_c01.jpg scan_box=859,2238,1061,2314 size=700x263
2026-12-02 12:19:40 UTC  READINGS  places=15 letters=30 seen_sha256=12a9cb4541239cba296c1a8c09b482f8b18669c0abf13a74d759b6bfbcd038ea
2026-12-02 12:20:53 UTC  CROP  P15 P15_c01.jpg scan_box=778,1753,1046,1833 size=700x209
2026-12-02 12:20:53 UTC  CROP  P17 P17_c02.jpg scan_box=870,2001,1107,2108 size=700x316
2026-12-02 12:20:54 UTC  CROP  P18 P18_c02.jpg scan_box=374,2185,721,2271 size=700x173
2026-12-02 12:23:42 UTC  APPLY  places=15 changed=5 page_sha256=b01b73f5d478b7b7dd23621ba33d716f591ae32158363f58a08aa144e4dc5ab1 answers_sha256=a46d2648732fb3d545bd03073a7d34fb10a7ec933c87b364105b41ca87f4e8dc unknown_commands=0
2026-12-02 12:23:42 UTC  DONE  all conditions hold
2026-12-02 13:00:39 UTC  DONE  all conditions hold
```
