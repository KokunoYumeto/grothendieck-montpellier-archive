# How the run worked: Q84_04_84_075

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q84_04_84_075

Page: cote 84, scan 75. Written by tools/done.py from out/progress.log, 2026-12-02 12:13:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 7 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 9 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:53:35 UTC  PLACES  places=15 pictures=6 his=0 placed_by_map=23
2026-12-02 11:54:36 UTC  CROP  P01 P01_c01.jpg scan_box=600,65,704,134 size=700x464
2026-12-02 11:54:37 UTC  CROP  P03 P03_c01.jpg scan_box=283,177,451,254 size=700x321
2026-12-02 11:54:37 UTC  CROP  P06 P06_c01.jpg scan_box=905,503,1202,614 size=700x262
2026-12-02 11:54:38 UTC  CROP  P06 P06_c02.jpg scan_box=1253,492,1680,630 size=700x226
2026-12-02 11:54:38 UTC  CROP  P07 P07_c01.jpg scan_box=313,665,609,757 size=700x218
2026-12-02 11:54:38 UTC  CROP  P11 P11_c01.jpg scan_box=681,941,832,1038 size=700x450
2026-12-02 11:54:39 UTC  CROP  P16 P16_c01.jpg scan_box=569,1144,917,1388 size=700x491
2026-12-02 11:54:39 UTC  CROP  P16 P16_c02.jpg scan_box=911,1115,1459,1277 size=700x207
2026-12-02 11:54:40 UTC  CROP  P17 P17_c01.jpg scan_box=727,1426,977,1534 size=700x302
2026-12-02 11:54:40 UTC  CROP  P18 P18_c01.jpg scan_box=689,1556,981,1667 size=700x266
2026-12-02 11:54:41 UTC  CROP  P19 P19_c01.jpg scan_box=595,1772,980,1921 size=700x271
2026-12-02 11:54:41 UTC  CROP  P19 P19_c02.jpg scan_box=699,1871,1101,2002 size=700x228
2026-12-02 11:54:42 UTC  CROP  P20 P20_c01.jpg scan_box=338,2017,446,2095 size=700x506 on=G06
2026-12-02 11:54:43 UTC  CROP  P21 P21_c01.jpg scan_box=440,2014,617,2098 size=700x332 on=G06
2026-12-02 11:54:43 UTC  CROP  P23 P23_c01.jpg scan_box=628,2270,1194,2340 size=700x87
2026-12-02 11:54:43 UTC  CROP  P24 P24_c01.jpg scan_box=11,43,299,439 size=509x700 on=page.jpg
2026-12-02 11:54:44 UTC  CROP  P25 P25_c01.jpg scan_box=1022,1498,1386,1933 size=586x700 on=page.jpg
2026-12-02 11:54:44 UTC  CROP  P26 P26_c01.jpg scan_box=1281,1323,1669,1906 size=466x700 on=page.jpg
2026-12-02 11:56:55 UTC  READINGS  places=15 letters=27 seen_sha256=01866710ba6e66c74af48d9d4bab9f8c337da3381d278a60fff4d49456d32f84
2026-12-02 11:58:24 UTC  CROP  P26 P26_c02.jpg scan_box=15,59,291,235 size=700x446 on=page.jpg
2026-12-02 11:58:24 UTC  CROP  X01 X01_c01.jpg scan_box=680,875,817,945 size=700x358 on=G03
2026-12-02 12:00:50 UTC  APPLY  places=15 changed=12 page_sha256=872c952669f012b68d1b8da43e2d00d84e6378ecc237f63045b0f749e5bb5e34 answers_sha256=de980032a2eb822dd29701dede21024dbe2d9f8f9e55b31c4b81507bd22080fe unknown_commands=1
2026-12-02 12:00:50 UTC  DONE  all conditions hold
2026-12-02 12:02:06 UTC  APPLY  places=15 changed=12 page_sha256=b578877154301b403e7bf1a2bba453c5f7ab85144644451d573660c6f017e562 answers_sha256=a91ac73f496591edfd64fddedfed50b98f58b315ff56ab3ffd46efe5f6913ccd unknown_commands=0
2026-12-02 12:02:06 UTC  DONE  all conditions hold
2026-12-02 12:13:47 UTC  DONE  all conditions hold
```
