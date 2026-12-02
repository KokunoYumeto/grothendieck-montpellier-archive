# How the run worked: Q9_20_9_012

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q9_20_9_012

Page: cote 9, scan 12. Written by tools/done.py from out/progress.log, 2026-12-02 12:25:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 2 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:45:10 UTC  PLACES  places=13 pictures=6 his=0 placed_by_map=23
2026-12-02 11:46:36 UTC  CROP  P02 P02_c01.jpg scan_box=565,157,1021,229 size=700x111
2026-12-02 11:46:36 UTC  CROP  P05 P05_c01.jpg scan_box=607,285,773,360 size=700x316
2026-12-02 11:46:36 UTC  CROP  P06 P06_c01.jpg scan_box=629,370,1125,435 size=700x92
2026-12-02 11:46:36 UTC  CROP  P09 P09_c01.jpg scan_box=633,584,1177,644 size=700x77
2026-12-02 11:46:37 UTC  CROP  P10 P10_c01.jpg scan_box=900,720,1156,779 size=700x161
2026-12-02 11:46:37 UTC  CROP  P11 P11_c01.jpg scan_box=568,866,1051,936 size=700x101
2026-12-02 11:46:37 UTC  CROP  P16 P16_c01.jpg scan_box=870,1210,1350,1358 size=700x216
2026-12-02 11:46:37 UTC  CROP  P16 P16_c02.jpg scan_box=1030,1216,1126,1337 size=555x700
2026-12-02 11:46:38 UTC  CROP  P17 P17_c01.jpg scan_box=563,1411,819,1500 size=700x243
2026-12-02 11:46:38 UTC  CROP  P17 P17_c02.jpg scan_box=809,1384,1361,1513 size=700x164
2026-12-02 11:46:38 UTC  CROP  P19 P19_c01.jpg scan_box=516,1845,685,1912 size=700x278
2026-12-02 11:46:38 UTC  CROP  P22 P22_c01.jpg scan_box=1262,1924,1574,1977 size=700x119
2026-12-02 11:46:39 UTC  CROP  P24 P24_c01.jpg scan_box=1187,350,1604,430 size=700x134 on=G01
2026-12-02 11:46:39 UTC  CROP  P25 P25_c01.jpg scan_box=1359,1204,1665,1436 size=700x531 on=G04
2026-12-02 11:46:39 UTC  CROP  P26 P26_c01.jpg scan_box=20,1262,358,1508 size=700x509 on=G04
2026-12-02 11:46:40 UTC  CROP  P15 P15_c01.jpg scan_box=1326,1147,1536,1202 size=700x183 on=G04
2026-12-02 11:47:36 UTC  READINGS  places=13 letters=25 seen_sha256=d8c23055c74c511f251a84ca2051d36ef1409834b4bac9b2bde6f756ffd87d6e
2026-12-02 11:49:21 UTC  CROP  P02 P02_c02.jpg scan_box=1343,75,1670,182 size=700x229 on=page.jpg
2026-12-02 11:49:21 UTC  CROP  X01 X01_c01.jpg scan_box=330,1648,661,1707 size=700x125 on=G06
2026-12-02 11:51:03 UTC  APPLY  places=13 changed=8 page_sha256=f8eba6ce1de2170939089fdaa6a664117844cb8fd3785a2ac32ab85dd6f9975a answers_sha256=4d7a1115da628fe19eff27e07c88376be8956fbee8d8a9bb825621dfd9fb8b02 unknown_commands=0
2026-12-02 11:51:03 UTC  DONE  all conditions hold
2026-12-02 12:25:22 UTC  DONE  all conditions hold
```
