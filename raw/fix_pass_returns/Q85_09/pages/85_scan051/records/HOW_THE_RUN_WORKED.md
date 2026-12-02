# How the run worked: Q85_09_85_051

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q85_09_85_051

Page: cote 85, scan 51. Written by tools/done.py from out/progress.log, 2026-12-02 12:07:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 1 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 2 |
| SKELETON | 4 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 13 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:57:16 UTC  PLACES  places=19 pictures=7 his=0 placed_by_map=24
2026-12-02 11:58:31 UTC  CROP  P03 P03_c01.jpg scan_box=634,138,833,231 size=700x327
2026-12-02 11:58:31 UTC  CROP  P05 P05_c01.jpg scan_box=305,255,571,323 size=700x179
2026-12-02 11:58:31 UTC  CROP  P06 P06_c01.jpg scan_box=1372,255,1584,302 size=700x155
2026-12-02 11:58:32 UTC  CROP  P07 P07_c01.jpg scan_box=912,323,1112,394 size=700x248
2026-12-02 11:58:32 UTC  CROP  P09 P09_c01.jpg scan_box=292,411,670,500 size=700x165
2026-12-02 11:58:32 UTC  CROP  P10 P10_c01.jpg scan_box=697,410,1068,488 size=700x147
2026-12-02 11:58:32 UTC  CROP  P13 P13_c01.jpg scan_box=353,668,544,771 size=700x377
2026-12-02 11:58:32 UTC  CROP  P14 P14_c01.jpg scan_box=579,702,696,772 size=700x419
2026-12-02 11:58:33 UTC  CROP  P17 P17_c01.jpg scan_box=1198,925,1667,1053 size=700x191
2026-12-02 11:58:33 UTC  CROP  P18 P18_c01.jpg scan_box=542,1049,653,1115 size=700x416
2026-12-02 11:58:33 UTC  CROP  P21 P21_c01.jpg scan_box=584,1296,919,1415 size=700x249
2026-12-02 11:58:33 UTC  CROP  P22 P22_c01.jpg scan_box=811,1419,899,1502 size=700x660
2026-12-02 11:58:33 UTC  CROP  P23 P23_c01.jpg scan_box=756,1891,1130,1977 size=700x161
2026-12-02 11:58:34 UTC  CROP  P24 P24_c01.jpg scan_box=1273,2193,1649,2319 size=700x235
2026-12-02 11:58:34 UTC  CROP  P25 P25_c01.jpg scan_box=11,537,406,884 size=700x615 on=page.jpg
2026-12-02 11:58:34 UTC  CROP  P26 P26_c01.jpg scan_box=26,539,424,612 size=700x128
2026-12-02 11:58:34 UTC  CROP  P27 P27_c01.jpg scan_box=19,610,404,870 size=700x473 on=M01
2026-12-02 11:58:34 UTC  CROP  P28 P28_c01.jpg scan_box=35,825,428,910 size=700x151 on=M01
2026-12-02 11:58:34 UTC  CROP  P29 P29_c01.jpg scan_box=11,1111,410,1518 size=686x700 on=page.jpg
2026-12-02 12:00:19 UTC  CROP  P13 P13_c02.jpg scan_box=239,697,498,809 size=700x303 on=page.jpg
2026-12-02 12:00:19 UTC  CROP  P17 P17_c02.jpg scan_box=1480,926,1672,1042 size=700x423
2026-12-02 12:00:19 UTC  CROP  X01 X01_c01.jpg scan_box=250,1593,837,1808 size=700x256 on=page.jpg
2026-12-02 12:00:20 UTC  CROP  X02 X02_c01.jpg scan_box=808,1597,1629,1792 size=700x166 on=page.jpg
2026-12-02 12:01:07 UTC  READINGS  places=19 letters=37 seen_sha256=3868b0233eaf64df08c45f3c39c8018852b76c63143c6ffa8888b84dbf368a22
2026-12-02 12:06:03 UTC  APPLY  places=19 changed=7 page_sha256=11b722e67ad520cbd6f8adb6954c0cf715d1efe3b41738cae5b0f252ba7137eb answers_sha256=bd2f7e650d2f902ec0c734cb7634b4ffc0d4745f930de08f4b10e846e29de174 unknown_commands=0
2026-12-02 12:06:04 UTC  DONE  all conditions hold
2026-12-02 12:07:21 UTC  DONE  all conditions hold
```
