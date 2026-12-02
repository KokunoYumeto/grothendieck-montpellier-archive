# How the run worked: P78_11_78_057

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P78_11_78_057

Page: cote 78, scan 57. Written by tools/done.py from out/progress.log, 2026-12-02 08:23:32 UTC.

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
| a letter | 9 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 11 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:05:40 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=23
2026-12-02 08:07:06 UTC  CROP  P01 P01_c01.jpg scan_box=827,66,935,145 size=700x512
2026-12-02 08:07:06 UTC  CROP  P02 P02_c01.jpg scan_box=1249,57,1337,142 size=700x676
2026-12-02 08:07:06 UTC  CROP  P04 P04_c01.jpg scan_box=318,428,599,512 size=700x209
2026-12-02 08:07:06 UTC  CROP  P06 P06_c01.jpg scan_box=1102,394,1626,505 size=700x148
2026-12-02 08:07:07 UTC  CROP  P07 P07_c01.jpg scan_box=1102,554,1479,634 size=700x149
2026-12-02 08:07:07 UTC  CROP  P10 P10_c01.jpg scan_box=1004,700,1397,799 size=700x176
2026-12-02 08:07:07 UTC  CROP  P11 P11_c01.jpg scan_box=477,984,989,1106 size=700x167
2026-12-02 08:07:07 UTC  CROP  P11 P11_c02.jpg scan_box=995,991,1471,1102 size=700x163
2026-12-02 08:07:07 UTC  CROP  P11 P11_c03.jpg scan_box=682,1103,1403,1219 size=700x113
2026-12-02 08:07:07 UTC  CROP  P11 P11_c04.jpg scan_box=666,1214,962,1296 size=700x194
2026-12-02 08:07:08 UTC  CROP  P13 P13_c01.jpg scan_box=1287,1408,1523,1494 size=700x255
2026-12-02 08:07:08 UTC  CROP  P14 P14_c01.jpg scan_box=371,1534,590,1630 size=700x307
2026-12-02 08:07:08 UTC  CROP  P15 P15_c01.jpg scan_box=934,1544,1028,1622 size=700x581
2026-12-02 08:07:08 UTC  CROP  P17 P17_c01.jpg scan_box=733,1593,893,1656 size=700x276
2026-12-02 08:07:08 UTC  CROP  P18 P18_c01.jpg scan_box=1395,1620,1628,1721 size=700x303
2026-12-02 08:07:08 UTC  CROP  P20 P20_c01.jpg scan_box=598,1844,775,1920 size=700x301
2026-12-02 08:07:09 UTC  CROP  P21 P21_c01.jpg scan_box=322,1912,879,2043 size=700x165
2026-12-02 08:07:09 UTC  CROP  P21 P21_c02.jpg scan_box=802,1896,1475,1989 size=700x97
2026-12-02 08:09:02 UTC  READINGS  places=16 letters=32 seen_sha256=f006ed004dd1a750c96a805e15a89dce7e4e52cca340e57eaf01f0df528a8ca9
2026-12-02 08:10:43 UTC  CROP  P18 P18_c02.jpg scan_box=352,1703,519,1778 size=700x314 on=G05
2026-12-02 08:12:17 UTC  APPLY  places=16 changed=3 page_sha256=948783b05e3ef8c6f0aa860f653a5efaa4de15243a117abd045ef1921b41ccbe answers_sha256=45e932ec9a3fd8ef6dfccfa154f88d91e31cd77e21c87a833a3ecbcbf2ad5331 unknown_commands=0
2026-12-02 08:12:17 UTC  DONE  all conditions hold
2026-12-02 08:23:32 UTC  DONE  all conditions hold
```
