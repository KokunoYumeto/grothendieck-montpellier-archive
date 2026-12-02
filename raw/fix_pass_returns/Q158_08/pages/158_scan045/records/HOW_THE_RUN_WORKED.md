# How the run worked: Q158_08_158_045

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q158_08_158_045

Page: cote 158, scan 45. Written by tools/done.py from out/progress.log, 2026-12-02 12:11:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 1 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 10 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:45:32 UTC  PLACES  places=16 pictures=6 his=0 placed_by_map=20
2026-12-02 11:47:02 UTC  CROP  P02 P02_c01.jpg scan_box=926,277,1515,379 size=700x121
2026-12-02 11:47:02 UTC  CROP  P03 P03_c01.jpg scan_box=765,372,986,443 size=700x225
2026-12-02 11:47:02 UTC  CROP  P04 P04_c01.jpg scan_box=613,501,733,576 size=700x438
2026-12-02 11:47:02 UTC  CROP  P04 P04_c02.jpg scan_box=202,501,277,564 size=700x588
2026-12-02 11:47:03 UTC  CROP  P05 P05_c01.jpg scan_box=225,550,658,654 size=700x168
2026-12-02 11:47:03 UTC  CROP  P06 P06_c01.jpg scan_box=914,566,1234,660 size=700x206
2026-12-02 11:47:03 UTC  CROP  P07 P07_c01.jpg scan_box=1403,662,1640,773 size=700x328
2026-12-02 11:47:03 UTC  CROP  P08 P08_c01.jpg scan_box=564,970,851,1066 size=700x234
2026-12-02 11:47:03 UTC  CROP  P09 P09_c01.jpg scan_box=860,1060,1472,1171 size=700x127
2026-12-02 11:47:04 UTC  CROP  P11 P11_c01.jpg scan_box=1430,1229,1598,1312 size=700x346
2026-12-02 11:47:04 UTC  CROP  P12 P12_c01.jpg scan_box=1017,1350,1114,1415 size=700x469
2026-12-02 11:47:04 UTC  CROP  P13 P13_c01.jpg scan_box=1327,1325,1611,1438 size=700x279
2026-12-02 11:47:04 UTC  CROP  P15 P15_c01.jpg scan_box=993,1417,1172,1523 size=700x415
2026-12-02 11:47:04 UTC  CROP  P16 P16_c01.jpg scan_box=274,1533,801,1642 size=700x145
2026-12-02 11:47:04 UTC  CROP  P18 P18_c01.jpg scan_box=644,1956,932,2070 size=700x277
2026-12-02 11:47:05 UTC  CROP  P18 P18_c02.jpg scan_box=262,1997,374,2048 size=700x319
2026-12-02 11:47:05 UTC  CROP  P19 P19_c01.jpg scan_box=421,2080,551,2134 size=700x291
2026-12-02 11:47:05 UTC  CROP  P20 P20_c01.jpg scan_box=1192,1997,1649,2123 size=700x193
2026-12-02 11:48:23 UTC  READINGS  places=16 letters=32 seen_sha256=c5a926472986dd1c61dda90498ac6a4c21a0a8097b1314aae3c95f43a93d0fdb
2026-12-02 11:50:12 UTC  CROP  P07 P07_c02.jpg scan_box=520,759,1035,856 size=700x132
2026-12-02 11:51:44 UTC  APPLY  places=16 changed=5 page_sha256=4d51230f453dc31126698d7f663b24a02763c1ff2a52d68ddaaa363cc39fd1b8 answers_sha256=c40b6054dfc47e7c3f9e2f64cfef3d29945502e2dc0f8e8b9a50a9e2a048161a unknown_commands=0
2026-12-02 11:51:45 UTC  DONE  all conditions hold
2026-12-02 12:11:13 UTC  DONE  all conditions hold
```
