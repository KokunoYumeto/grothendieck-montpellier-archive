# How the run worked: Q84_01_84_061

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q84_01_84_061

Page: cote 84, scan 61. Written by tools/done.py from out/progress.log, 2026-12-02 12:04:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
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
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 3 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:53:11 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=20
2026-12-02 11:54:59 UTC  CROP  P03 P03_c01.jpg scan_box=1452,79,1570,124 size=700x267
2026-12-02 11:54:59 UTC  CROP  P07 P07_c01.jpg scan_box=735,265,1042,370 size=700x239 on=G02
2026-12-02 11:55:00 UTC  CROP  P08 P08_c01.jpg scan_box=347,386,744,469 size=700x146
2026-12-02 11:55:00 UTC  CROP  P09 P09_c01.jpg scan_box=631,486,765,545 size=700x308
2026-12-02 11:55:00 UTC  CROP  P10 P10_c01.jpg scan_box=978,547,1040,606 size=700x666
2026-12-02 11:55:00 UTC  CROP  P11 P11_c01.jpg scan_box=1177,648,1390,757 size=700x358
2026-12-02 11:55:00 UTC  CROP  P13 P13_c01.jpg scan_box=772,938,1042,1054 size=700x301
2026-12-02 11:55:01 UTC  CROP  P14 P14_c01.jpg scan_box=571,1133,967,1261 size=700x226
2026-12-02 11:55:01 UTC  CROP  P17 P17_c01.jpg scan_box=204,1837,486,1920 size=700x206
2026-12-02 11:55:01 UTC  CROP  P18 P18_c01.jpg scan_box=568,1911,986,1982 size=700x119
2026-12-02 11:55:01 UTC  CROP  P19 P19_c01.jpg scan_box=586,2118,819,2196 size=700x234
2026-12-02 11:55:01 UTC  CROP  P19 P19_c02.jpg scan_box=1006,2090,1330,2191 size=700x218
2026-12-02 11:55:02 UTC  CROP  X01 X01_c01.jpg scan_box=1136,382,1654,477 size=700x128 on=G02
2026-12-02 11:55:02 UTC  CROP  X02 X02_c01.jpg scan_box=1236,1283,1657,1386 size=700x171 on=G04
2026-12-02 11:55:02 UTC  CROP  X03 X03_c01.jpg scan_box=1346,2074,1645,2204 size=700x304 on=G05
2026-12-02 11:57:13 UTC  READINGS  places=11 letters=21 seen_sha256=df33e72663df57744ec3ae61fef42deadccba4feccbc026669815b35ccb729f7
2026-12-02 11:59:53 UTC  CROP  X02 X02_c02.jpg scan_box=1142,1187,1629,1275 size=700x126 on=G04
2026-12-02 12:01:49 UTC  APPLY  places=11 changed=9 page_sha256=3dbc50ae4f0506af1f6717f1833b7526b62a02b34f11ee13c4fef187885f75f1 answers_sha256=8d4b4dc6c950f961633dd7c72a71ab23f38d043ffe23d53271e7e9c79701c224 unknown_commands=0
2026-12-02 12:01:49 UTC  DONE  all conditions hold
2026-12-02 12:03:06 UTC  DONE  all conditions hold
2026-12-02 12:04:31 UTC  DONE  all conditions hold
```
