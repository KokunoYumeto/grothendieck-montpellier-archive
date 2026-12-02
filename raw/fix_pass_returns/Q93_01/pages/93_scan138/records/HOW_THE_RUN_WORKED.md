# How the run worked: Q93_01_93_138

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_01_93_138

Page: cote 93, scan 138. Written by tools/done.py from out/progress.log, 2026-12-02 09:51:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 1 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 9 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 9 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:57:08 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=16
2026-12-02 08:57:51 UTC  CROP  P02 P02_c01.jpg scan_box=950,96,1228,156 size=700x151
2026-12-02 08:57:51 UTC  CROP  P02 P02_c02.jpg scan_box=945,53,1412,122 size=700x103
2026-12-02 08:57:52 UTC  CROP  P04 P04_c01.jpg scan_box=413,291,743,353 size=700x132
2026-12-02 08:57:52 UTC  CROP  P06 P06_c01.jpg scan_box=258,577,627,661 size=700x159 on=page.jpg
2026-12-02 08:57:52 UTC  CROP  P07 P07_c01.jpg scan_box=414,651,649,749 size=700x292
2026-12-02 08:57:52 UTC  CROP  P07 P07_c02.jpg scan_box=1007,580,1330,645 size=700x141
2026-12-02 08:57:52 UTC  CROP  P09 P09_c01.jpg scan_box=671,968,918,1031 size=700x179
2026-12-02 08:57:52 UTC  CROP  P10 P10_c01.jpg scan_box=995,1036,1489,1124 size=700x125 on=page.jpg
2026-12-02 08:57:53 UTC  CROP  P11 P11_c01.jpg scan_box=1011,1088,1405,1177 size=700x158
2026-12-02 08:57:53 UTC  CROP  P13 P13_c01.jpg scan_box=1143,1135,1546,1245 size=700x191 on=page.jpg
2026-12-02 08:57:53 UTC  CROP  P14 P14_c01.jpg scan_box=774,1380,1148,1458 size=700x146
2026-12-02 08:57:53 UTC  CROP  P15 P15_c01.jpg scan_box=602,1469,834,1542 size=700x220
2026-12-02 08:57:53 UTC  CROP  P16 P16_c01.jpg scan_box=927,1467,1265,1531 size=700x133
2026-12-02 08:57:53 UTC  CROP  P17 P17_c01.jpg scan_box=68,949,422,1181 size=700x459 on=page.jpg
2026-12-02 08:57:54 UTC  CROP  P17 P17_c02.jpg scan_box=75,1165,414,1390 size=700x465 on=page.jpg
2026-12-02 08:57:54 UTC  CROP  P18 P18_c01.jpg scan_box=1340,1139,1542,1253 size=700x395 on=page.jpg
2026-12-02 08:58:45 UTC  CROP  P17 P17_c03.jpg scan_box=64,953,433,1393 size=587x700 on=page.jpg
2026-12-02 08:59:16 UTC  READINGS  places=14 letters=27 seen_sha256=2bc24e0cbc602206641402f665cca6de1ceaea669fd29a3f89c3cad3012a6ffe
2026-12-02 09:00:04 UTC  CROP  P10 P10_c02.jpg scan_box=177,1090,405,1181 size=700x279 on=G03
2026-12-02 09:07:33 UTC  APPLY  places=14 changed=4 page_sha256=94a6403eb7a9151ba45dd9bdaefad740c76afdc3d7317aeae63fc29e1fd9d5fb answers_sha256=54b7da5c5bbe75ae7814b11efb921ab1a7cdcbe6292fa1cc7554fe257fad1511 unknown_commands=0
2026-12-02 09:07:33 UTC  DONE  all conditions hold
2026-12-02 09:48:49 UTC  APPLY  places=14 changed=4 page_sha256=94a6403eb7a9151ba45dd9bdaefad740c76afdc3d7317aeae63fc29e1fd9d5fb answers_sha256=f866eb0f587ec4dc6e5480e95370af04a9115244366f2d741021660e327bba23 unknown_commands=0
2026-12-02 09:48:49 UTC  DONE  all conditions hold
2026-12-02 09:49:49 UTC  APPLY  places=14 changed=4 page_sha256=94a6403eb7a9151ba45dd9bdaefad740c76afdc3d7317aeae63fc29e1fd9d5fb answers_sha256=f866eb0f587ec4dc6e5480e95370af04a9115244366f2d741021660e327bba23 unknown_commands=0
2026-12-02 09:49:49 UTC  DONE  all conditions hold
2026-12-02 09:51:46 UTC  DONE  all conditions hold
```
