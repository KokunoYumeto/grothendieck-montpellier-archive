# How the run worked: P79_28_79_259

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_28_79_259

Page: cote 79, scan 259. Written by tools/done.py from out/progress.log, 2026-12-02 08:36:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 1 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 6 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-01 18:41:19 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=20
2026-12-01 18:42:03 UTC  CROP  P01 P01_c01.jpg scan_box=819,103,1260,212 size=700x173
2026-12-01 18:42:04 UTC  CROP  P01 P01_c02.jpg scan_box=485,242,738,349 size=700x296
2026-12-01 18:42:04 UTC  CROP  P01 P01_c03.jpg scan_box=1081,208,1490,329 size=700x207
2026-12-01 18:42:06 UTC  CROP  P03 P03_c01.jpg scan_box=1365,537,1493,639 size=700x558
2026-12-01 18:42:07 UTC  CROP  P04 P04_c01.jpg scan_box=549,672,720,751 size=700x323
2026-12-01 18:42:08 UTC  CROP  P06 P06_c01.jpg scan_box=317,781,562,886 size=700x300
2026-12-01 18:42:08 UTC  CROP  P07 P07_c01.jpg scan_box=1024,704,1425,914 size=700x367
2026-12-01 18:42:08 UTC  CROP  P10 P10_c01.jpg scan_box=1024,1063,1278,1157 size=700x259
2026-12-01 18:42:09 UTC  CROP  P14 P14_c01.jpg scan_box=1255,1371,1578,1463 size=700x199 on=G04
2026-12-01 18:42:09 UTC  CROP  P16 P16_c01.jpg scan_box=560,1593,1196,1716 size=700x135
2026-12-01 18:42:09 UTC  CROP  P16 P16_c02.jpg scan_box=1184,1568,1624,1682 size=700x181
2026-12-01 18:42:10 UTC  CROP  P17 P17_c01.jpg scan_box=556,1756,1156,1913 size=700x183
2026-12-01 18:42:10 UTC  CROP  P17 P17_c02.jpg scan_box=1139,1670,1618,1885 size=700x314
2026-12-01 18:42:11 UTC  CROP  P18 P18_c01.jpg scan_box=634,1904,1177,2046 size=700x183
2026-12-01 18:42:58 UTC  READINGS  places=11 letters=22 seen_sha256=ae0271775626f89f978e4e9ddfa70b359feaeaa1c47c141c6c29f1ac38bb470d
2026-12-02 08:11:30 UTC  APPLY  places=11 changed=4 page_sha256=63acda2ee1087f696cafa2d1f86874b0213a9931c3fabd045022741ee752ea55 answers_sha256=53f36ee980a06e7327e9c04840f94ada62b03d20d1fac13df102e22395e4fe76 unknown_commands=1
2026-12-02 08:11:30 UTC  DONE  all conditions hold
2026-12-02 08:12:41 UTC  APPLY  places=11 changed=4 page_sha256=41f686be9d45509ad8a72b47527efda57a61fce1243809c51d1beac626391c53 answers_sha256=67becaf075253d6d98f94d315edb9de406e39724ba612697704f0e66939a51fe unknown_commands=0
2026-12-02 08:12:41 UTC  DONE  all conditions hold
2026-12-02 08:36:59 UTC  DONE  all conditions hold
```
