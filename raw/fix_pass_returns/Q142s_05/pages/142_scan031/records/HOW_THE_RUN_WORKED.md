# How the run worked: Q142s_05_142_031

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q142s_05_142_031

Page: cote 142, scan 31. Written by tools/done.py from out/progress.log, 2026-12-02 15:43:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 1 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 9 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 11 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| changed, without a close-up | 1 |
| kept, on a close-up | 4 |

Changed without a close-up: P17 (none (G04 x0.72)).

## The log

```
2026-12-02 15:37:14 UTC  PLACES  places=16 pictures=6 his=1 placed_by_map=18
2026-12-02 15:38:43 UTC  CROP  P01 P01_c01.jpg scan_box=509,198,632,253 size=700x313
2026-12-02 15:38:43 UTC  CROP  P02 P02_c01.jpg scan_box=830,397,985,481 size=700x379 on=G02
2026-12-02 15:38:44 UTC  CROP  X01 X01_c01.jpg scan_box=605,895,1055,1001 size=700x165 on=G03
2026-12-02 15:38:44 UTC  CROP  P06 P06_c01.jpg scan_box=270,1112,685,1214 size=700x172
2026-12-02 15:38:44 UTC  CROP  P07 P07_c01.jpg scan_box=721,1138,1054,1241 size=700x217
2026-12-02 15:38:44 UTC  CROP  P07 P07_c02.jpg scan_box=1167,1111,1342,1207 size=700x384
2026-12-02 15:38:44 UTC  CROP  P08 P08_c01.jpg scan_box=392,1297,716,1373 size=700x164
2026-12-02 15:38:45 UTC  CROP  P10 P10_c01.jpg scan_box=829,1466,1000,1538 size=700x295
2026-12-02 15:38:45 UTC  CROP  P11 P11_c01.jpg scan_box=454,1569,956,1692 size=700x172
2026-12-02 15:38:45 UTC  CROP  P12 P12_c01.jpg scan_box=783,1634,1001,1741 size=700x344
2026-12-02 15:38:45 UTC  CROP  P13 P13_c01.jpg scan_box=696,1816,1012,1941 size=700x277
2026-12-02 15:38:45 UTC  CROP  P14 P14_c01.jpg scan_box=565,1913,759,2006 size=700x336
2026-12-02 15:38:46 UTC  CROP  P18 P18_c01.jpg scan_box=1354,2156,1661,2243 size=700x198
2026-12-02 15:38:46 UTC  CROP  P19 P19_c01.jpg scan_box=1088,245,1615,461 size=700x287 on=G02
2026-12-02 15:38:46 UTC  CROP  P20 P20_c01.jpg scan_box=1139,15,1669,239 size=700x296 on=page.jpg
2026-12-02 15:38:46 UTC  CROP  P21 P21_c01.jpg scan_box=31,163,522,438 size=700x392 on=page.jpg
2026-12-02 15:38:46 UTC  CROP  P22 P22_c01.jpg scan_box=1226,99,1665,239 size=700x223 on=page.jpg
2026-12-02 15:40:12 UTC  READINGS  places=16 letters=19 seen_sha256=bb4176ebd414311d2cc52379ba41f1a9e59b4721372ac9ab8c5958a96593e5d9
2026-12-02 15:40:54 UTC  CROP  X01 X01_c02.jpg scan_box=762,891,1058,987 size=700x227 on=G02
2026-12-02 15:40:54 UTC  CROP  P20 P20_c02.jpg scan_box=27,155,526,438 size=700x397 on=page.jpg
2026-12-02 15:40:54 UTC  CROP  P21 P21_c02.jpg scan_box=1445,39,1669,183 size=700x450 on=page.jpg
2026-12-02 15:40:54 UTC  CROP  P22 P22_c02.jpg scan_box=1092,248,1605,464 size=700x295 on=G02
2026-12-02 15:43:19 UTC  APPLY  places=16 changed=13 page_sha256=1b19bd737476d17eaf5ee7477f862da21af4913729a4ef2ad69cf608a3c0c3ca answers_sha256=6c5dcadd9caee2ee822533240d77fed86cb888f13631e60ef71200e19e019859 unknown_commands=0
2026-12-02 15:43:19 UTC  DONE  all conditions hold
```
