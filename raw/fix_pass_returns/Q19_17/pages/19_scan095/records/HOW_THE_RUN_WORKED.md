# How the run worked: Q19_17_19_095

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q19_17_19_095

Page: cote 19, scan 95. Written by tools/done.py from out/progress.log, 2026-12-02 12:01:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| PAGE | 5 |
| SENSE | 2 |
| SKELETON | 6 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 18 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 10 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:44:39 UTC  PLACES  places=20 pictures=4 his=0 placed_by_map=27
2026-12-02 11:46:10 UTC  CROP  P01 P01_c01.jpg scan_box=398,115,483,253 size=431x700
2026-12-02 11:46:10 UTC  CROP  P02 P02_c01.jpg scan_box=653,264,734,327 size=700x544
2026-12-02 11:46:10 UTC  CROP  P03 P03_c01.jpg scan_box=1232,246,1312,309 size=700x551
2026-12-02 11:46:10 UTC  CROP  P04 P04_c01.jpg scan_box=449,373,556,422 size=700x321
2026-12-02 11:46:11 UTC  CROP  P05 P05_c01.jpg scan_box=1201,313,1265,389 size=589x700
2026-12-02 11:46:11 UTC  CROP  P05 P05_c02.jpg scan_box=1293,311,1478,390 size=700x299
2026-12-02 11:46:11 UTC  CROP  P06 P06_c01.jpg scan_box=452,453,642,509 size=700x206
2026-12-02 11:46:11 UTC  CROP  P07 P07_c01.jpg scan_box=682,402,800,463 size=700x362
2026-12-02 11:46:11 UTC  CROP  P07 P07_c02.jpg scan_box=966,381,1109,446 size=700x318
2026-12-02 11:46:11 UTC  CROP  P07 P07_c03.jpg scan_box=1146,368,1263,440 size=700x431
2026-12-02 11:46:12 UTC  CROP  P10 P10_c01.jpg scan_box=863,590,1069,666 size=700x258
2026-12-02 11:46:12 UTC  CROP  P12 P12_c01.jpg scan_box=1386,558,1588,628 size=700x243
2026-12-02 11:46:12 UTC  CROP  P13 P13_c01.jpg scan_box=973,678,1085,742 size=700x400
2026-12-02 11:46:12 UTC  CROP  P14 P14_c01.jpg scan_box=484,794,574,893 size=636x700
2026-12-02 11:46:12 UTC  CROP  P14 P14_c02.jpg scan_box=594,777,824,870 size=700x283
2026-12-02 11:46:13 UTC  CROP  P15 P15_c01.jpg scan_box=1057,733,1555,820 size=700x122
2026-12-02 11:46:13 UTC  CROP  P16 P16_c01.jpg scan_box=222,901,341,1009 size=700x635
2026-12-02 11:46:13 UTC  CROP  P16 P16_c02.jpg scan_box=486,868,819,978 size=700x231
2026-12-02 11:46:13 UTC  CROP  P18 P18_c01.jpg scan_box=1457,821,1547,880 size=700x459
2026-12-02 11:46:13 UTC  CROP  P19 P19_c01.jpg scan_box=203,1235,354,1318 size=700x385
2026-12-02 11:46:13 UTC  CROP  P27 P27_c01.jpg scan_box=1141,1664,1234,1768 size=626x700
2026-12-02 11:47:51 UTC  CROP  P16 P16_c03.jpg scan_box=587,885,652,977 size=495x700
2026-12-02 11:48:41 UTC  READINGS  places=20 letters=40 seen_sha256=f73285a9deb0103fee941284e0abb59bc50b1d1537f7902ae8d6fcb565e9ce70
2026-12-02 11:50:56 UTC  CROP  P16 P16_c04.jpg scan_box=640,885,722,949 size=700x546
2026-12-02 11:50:56 UTC  CROP  X01 X01_c01.jpg scan_box=797,699,939,768 size=700x340 on=G03
2026-12-02 11:50:56 UTC  CROP  X02 X02_c01.jpg scan_box=1236,1153,1423,1250 size=700x363 on=G04
2026-12-02 11:50:56 UTC  CROP  X03 X03_c01.jpg scan_box=1376,1874,1612,2016 size=700x421 on=page.jpg
2026-12-02 11:52:59 UTC  APPLY  places=20 changed=9 page_sha256=1b61f379c7eaed8c07bb67e4d1c14ca87dc9015de0351be8b1b086b5030cd7e2 answers_sha256=6edf77bcba5afa1af1816bf4e904c12662865e8a73a7a1a135c4bd1d1f9809ce unknown_commands=0
2026-12-02 11:52:59 UTC  DONE  all conditions hold
2026-12-02 12:01:25 UTC  DONE  all conditions hold
```
