# How the run worked: Q31_13_31_049

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q31_13_31_049

Page: cote 31, scan 49. Written by tools/done.py from out/progress.log, 2026-12-02 12:58:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 16 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 15 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:45:59 UTC  PLACES  places=20 pictures=3 his=0 placed_by_map=29
2026-12-02 12:47:50 UTC  CROP  P01 P01_c01.jpg scan_box=867,75,1044,129 size=700x214
2026-12-02 12:47:51 UTC  CROP  P02 P02_c01.jpg scan_box=1066,66,1349,147 size=700x200
2026-12-02 12:47:51 UTC  CROP  P03 P03_c01.jpg scan_box=528,116,966,184 size=700x109
2026-12-02 12:47:51 UTC  CROP  P04 P04_c01.jpg scan_box=851,235,1087,305 size=700x208
2026-12-02 12:47:51 UTC  CROP  P05 P05_c01.jpg scan_box=559,313,817,394 size=700x220
2026-12-02 12:47:52 UTC  CROP  P07 P07_c01.jpg scan_box=1150,388,1323,461 size=700x295
2026-12-02 12:47:52 UTC  CROP  P11 P11_c01.jpg scan_box=318,565,612,649 size=700x200
2026-12-02 12:47:52 UTC  CROP  P14 P14_c01.jpg scan_box=1385,658,1655,751 size=700x241
2026-12-02 12:47:52 UTC  CROP  P15 P15_c01.jpg scan_box=718,725,1054,808 size=700x173
2026-12-02 12:47:52 UTC  CROP  P17 P17_c01.jpg scan_box=336,821,542,894 size=700x248
2026-12-02 12:47:53 UTC  CROP  P18 P18_c01.jpg scan_box=847,808,1164,912 size=700x230
2026-12-02 12:47:53 UTC  CROP  P19 P19_c01.jpg scan_box=1195,805,1403,911 size=700x357
2026-12-02 12:49:48 UTC  CROP  P20 P20_c01.jpg scan_box=754,923,961,1008 size=700x287
2026-12-02 12:49:48 UTC  CROP  P21 P21_c01.jpg scan_box=1018,921,1100,992 size=700x606
2026-12-02 12:49:48 UTC  CROP  P22 P22_c01.jpg scan_box=1082,923,1173,992 size=700x531
2026-12-02 12:49:49 UTC  CROP  P23 P23_c01.jpg scan_box=1173,907,1354,991 size=700x325
2026-12-02 12:49:49 UTC  CROP  P25 P25_c01.jpg scan_box=534,1029,641,1100 size=700x464
2026-12-02 12:49:49 UTC  CROP  P27 P27_c01.jpg scan_box=503,1110,1066,1211 size=700x126
2026-12-02 12:49:49 UTC  CROP  P29 P29_c01.jpg scan_box=1219,1200,1379,1282 size=700x359
2026-12-02 12:51:25 UTC  READINGS  places=20 letters=38 seen_sha256=77dbae1f55e8a766ac787ce7aba0c700a4eb0fc1c4b26ed04ced4a98a3158cf4
2026-12-02 12:53:01 UTC  CROP  P27 P27_c02.jpg scan_box=507,1130,663,1212 size=700x368
2026-12-02 12:53:01 UTC  CROP  X01 X01_c01.jpg scan_box=937,1111,1078,1184 size=700x362 on=G03
2026-12-02 12:53:01 UTC  CROP  P02 P02_c02.jpg scan_box=622,78,742,132 size=700x315
2026-12-02 12:55:43 UTC  APPLY  places=20 changed=4 page_sha256=36083d66a325aece9572bbc2bbc352d8e0d24925c94b4165ba7aa7639ac156b8 answers_sha256=fc1c4afd56c962b97ded7970cf6b42ea17ccacfa72e763662d4a2de4e14fc4a9 unknown_commands=0
2026-12-02 12:55:43 UTC  DONE  all conditions hold
2026-12-02 12:58:11 UTC  DONE  all conditions hold
```
