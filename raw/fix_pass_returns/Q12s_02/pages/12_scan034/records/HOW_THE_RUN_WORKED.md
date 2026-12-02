# How the run worked: Q12s_02_12_034

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q12s_02_12_034

Page: cote 12, scan 34. Written by tools/done.py from out/progress.log, 2026-12-02 16:29:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 1 |
| PLAIN | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 3 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 1 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 16:01:20 UTC  PLACES  places=7 pictures=3 his=0 placed_by_map=17
2026-12-02 16:02:53 UTC  CROP  P05 P05_c01.jpg scan_box=289,898,1287,1016 size=700x83
2026-12-02 16:02:54 UTC  CROP  P06 P06_c01.jpg scan_box=277,1044,399,1129 size=700x488
2026-12-02 16:02:54 UTC  CROP  P09 P09_c01.jpg scan_box=661,1115,1181,1247 size=700x178
2026-12-02 16:02:54 UTC  CROP  P09 P09_c02.jpg scan_box=1125,1065,1661,1225 size=700x209
2026-12-02 16:02:54 UTC  CROP  P09 P09_c03.jpg scan_box=295,1263,815,1372 size=700x147
2026-12-02 16:02:54 UTC  CROP  P11 P11_c01.jpg scan_box=1374,1332,1680,1516 size=700x421 on=page.jpg
2026-12-02 16:02:54 UTC  CROP  P13 P13_c01.jpg scan_box=934,1588,1277,1671 size=700x169
2026-12-02 16:02:54 UTC  CROP  P14 P14_c01.jpg scan_box=1447,1588,1651,1659 size=700x244
2026-12-02 16:02:55 UTC  CROP  X03 X03_c01.jpg scan_box=997,1445,1165,1572 size=700x529 on=G03
2026-12-02 16:04:12 UTC  CROP  X01 X01_c01.jpg scan_box=467,235,904,347 size=700x179 on=G01
2026-12-02 16:04:12 UTC  CROP  X02 X02_c01.jpg scan_box=489,354,943,476 size=700x188 on=G01
2026-12-02 16:05:05 UTC  READINGS  places=7 letters=10 seen_sha256=8ddadb2db82198909d38985f80d76667cb2e39940eb7ea344a255d5b8b9fb852
2026-12-02 16:26:18 UTC  CROP  P15 P15_c01.jpg scan_box=1111,1697,1507,1782 size=700x150
2026-12-02 16:26:18 UTC  CROP  P17 P17_c01.jpg scan_box=1472,1790,1670,1864 size=700x262
2026-12-02 16:27:28 UTC  APPLY  places=7 changed=7 page_sha256=b78f540a947f68679beadd5a5b61177497bcff691199c43821b5a2d0eb3bb586 answers_sha256=38e48a1bd0b669ae1049af602561913cb19732ba0175b4d12b45680df066c5eb unknown_commands=0
2026-12-02 16:27:28 UTC  DONE  all conditions hold
2026-12-02 16:29:24 UTC  DONE  all conditions hold
```
