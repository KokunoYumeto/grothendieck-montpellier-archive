# How the run worked: Q121_11_121_019

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q121_11_121_019

Page: cote 121, scan 19. Written by tools/done.py from out/progress.log, 2026-12-02 09:51:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 4 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 11 |
| low | 5 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 10 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:27:06 UTC  PLACES  places=19 pictures=6 his=0 placed_by_map=37
2026-12-02 09:28:46 UTC  CROP  P01 P01_c01.jpg scan_box=204,19,808,142 size=700x143
2026-12-02 09:28:47 UTC  CROP  P04 P04_c01.jpg scan_box=723,301,942,392 size=700x291
2026-12-02 09:28:47 UTC  CROP  P06 P06_c01.jpg scan_box=292,485,544,568 size=700x231
2026-12-02 09:28:47 UTC  CROP  P08 P08_c01.jpg scan_box=981,555,1105,628 size=700x412
2026-12-02 09:28:47 UTC  CROP  P10 P10_c01.jpg scan_box=1397,617,1571,712 size=700x382
2026-12-02 09:28:47 UTC  CROP  P11 P11_c01.jpg scan_box=501,712,766,802 size=700x238
2026-12-02 09:28:47 UTC  CROP  P13 P13_c01.jpg scan_box=1192,798,1272,880 size=683x700
2026-12-02 09:28:48 UTC  CROP  P14 P14_c01.jpg scan_box=973,885,1326,972 size=700x173
2026-12-02 09:28:48 UTC  CROP  P14 P14_c02.jpg scan_box=1340,873,1613,963 size=700x231
2026-12-02 09:28:48 UTC  CROP  P15 P15_c01.jpg scan_box=308,977,510,1076 size=700x343
2026-12-02 09:28:48 UTC  CROP  P20 P20_c01.jpg scan_box=892,1047,1050,1154 size=700x474
2026-12-02 09:28:48 UTC  CROP  P20 P20_c02.jpg scan_box=1067,1052,1606,1141 size=700x116
2026-12-02 09:28:48 UTC  CROP  P21 P21_c01.jpg scan_box=878,1144,1149,1231 size=700x225
2026-12-02 09:28:49 UTC  CROP  P23 P23_c01.jpg scan_box=322,1264,476,1346 size=700x373
2026-12-02 09:28:49 UTC  CROP  P25 P25_c01.jpg scan_box=807,1225,1181,1324 size=700x185
2026-12-02 09:28:49 UTC  CROP  P26 P26_c01.jpg scan_box=489,1355,749,1534 size=700x482
2026-12-02 09:28:49 UTC  CROP  P26 P26_c02.jpg scan_box=788,1327,1144,1440 size=700x222
2026-12-02 09:28:49 UTC  CROP  P30 P30_c01.jpg scan_box=815,1801,910,1867 size=700x486
2026-12-02 09:28:49 UTC  CROP  P32 P32_c01.jpg scan_box=887,1866,1196,1970 size=700x236
2026-12-02 09:28:50 UTC  CROP  P35 P35_c01.jpg scan_box=359,2266,464,2329 size=700x420
2026-12-02 09:28:50 UTC  CROP  P38 P38_c01.jpg scan_box=123,688,374,865 size=700x494
2026-12-02 09:28:50 UTC  CROP  P38 P38_c02.jpg scan_box=27,847,317,1121 size=700x661
2026-12-02 09:30:50 UTC  READINGS  places=19 letters=37 seen_sha256=11e456fa36d4da443a9245bb9e0ae72316c088dc617e29c88bf06e207f3cbc87
2026-12-02 09:33:06 UTC  CROP  P38 P38_c03.jpg scan_box=177,803,302,882 size=700x442
2026-12-02 09:33:06 UTC  CROP  X01 X01_c01.jpg scan_box=648,960,761,1050 size=700x558 on=G03
2026-12-02 09:34:51 UTC  APPLY  places=19 changed=9 page_sha256=0353cb490edcbce80729307e2f57da3744dab289a42dfa307d90f6e7a32092df answers_sha256=acef459cde0011d741d16511e6c693abe25b765af43fd3f8ac981b6b5ca89355 unknown_commands=0
2026-12-02 09:34:51 UTC  DONE  all conditions hold
2026-12-02 09:47:55 UTC  APPLY  places=19 changed=9 page_sha256=215cb9f8629f59bcb99b6296a5b0ec65fdf45a09b2636d33d31b5d5225abf0e6 answers_sha256=ae0342a1c5fffecf4ae1a4adeb5883a2b724c0b902080b942aeab648d2817518 unknown_commands=0
2026-12-02 09:47:55 UTC  DONE  all conditions hold
2026-12-02 09:49:46 UTC  APPLY  places=19 changed=9 page_sha256=215cb9f8629f59bcb99b6296a5b0ec65fdf45a09b2636d33d31b5d5225abf0e6 answers_sha256=df95e4d02d6156fc9b62d7c10745fe93f24fac934f6fbf4346d51663955ae08c unknown_commands=0
2026-12-02 09:49:46 UTC  DONE  all conditions hold
2026-12-02 09:51:21 UTC  DONE  all conditions hold
```
