# How the run worked: Q59_01_59_012

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q59_01_59_012

Page: cote 59, scan 12. Written by tools/done.py from out/progress.log, 2026-12-02 09:50:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 1 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 4 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 9 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 8 |
| low | 3 |
| medium | 9 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:12:53 UTC  PLACES  places=20 pictures=4 his=0 placed_by_map=25
2026-12-02 09:14:18 UTC  CROP  P01 P01_c01.jpg scan_box=595,230,727,330 size=700x530
2026-12-02 09:14:18 UTC  CROP  P01 P01_c02.jpg scan_box=790,214,1142,313 size=700x197
2026-12-02 09:14:18 UTC  CROP  P03 P03_c01.jpg scan_box=622,491,777,616 size=700x565
2026-12-02 09:14:19 UTC  CROP  P03 P03_c02.jpg scan_box=873,483,1294,603 size=700x200
2026-12-02 09:14:19 UTC  CROP  P04 P04_c01.jpg scan_box=406,796,620,855 size=700x193
2026-12-02 09:14:19 UTC  CROP  P06 P06_c01.jpg scan_box=1019,719,1273,797 size=700x215
2026-12-02 09:14:19 UTC  CROP  P07 P07_c01.jpg scan_box=346,889,425,960 size=700x629
2026-12-02 09:14:19 UTC  CROP  P09 P09_c01.jpg scan_box=726,816,1076,905 size=700x178
2026-12-02 09:14:19 UTC  CROP  P10 P10_c01.jpg scan_box=1216,904,1301,962 size=700x478
2026-12-02 09:14:19 UTC  CROP  P11 P11_c01.jpg scan_box=1288,890,1443,957 size=700x303
2026-12-02 09:14:20 UTC  CROP  P12 P12_c01.jpg scan_box=1496,866,1580,943 size=700x642
2026-12-02 09:14:20 UTC  CROP  P13 P13_c01.jpg scan_box=792,1036,1046,1098 size=700x171
2026-12-02 09:14:20 UTC  CROP  P16 P16_c01.jpg scan_box=566,1120,743,1191 size=700x281
2026-12-02 09:14:20 UTC  CROP  P17 P17_c01.jpg scan_box=955,1059,1168,1160 size=700x332
2026-12-02 09:14:20 UTC  CROP  P18 P18_c01.jpg scan_box=1325,1078,1600,1203 size=700x318
2026-12-02 09:14:20 UTC  CROP  P20 P20_c01.jpg scan_box=265,1356,1038,1640 size=700x257
2026-12-02 09:14:20 UTC  CROP  P21 P21_c01.jpg scan_box=122,1949,732,2055 size=700x122
2026-12-02 09:14:21 UTC  CROP  P21 P21_c02.jpg scan_box=832,1896,1240,2011 size=700x197
2026-12-02 09:14:21 UTC  CROP  P22 P22_c01.jpg scan_box=258,1998,716,2097 size=700x151
2026-12-02 09:14:21 UTC  CROP  P24 P24_c01.jpg scan_box=446,2072,635,2128 size=700x207
2026-12-02 09:14:21 UTC  CROP  P26 P26_c01.jpg scan_box=32,551,377,1065 size=470x700
2026-12-02 09:14:21 UTC  CROP  P27 P27_c01.jpg scan_box=6,1909,270,2100 size=700x506 on=G03
2026-12-02 09:14:21 UTC  CROP  P28 P28_c01.jpg scan_box=28,1532,239,1638 size=700x352
2026-12-02 09:16:00 UTC  READINGS  places=20 letters=40 seen_sha256=568d338cf1936ada5bfb7da87d8b6fe0e8261895a1675f61ba21051e5be75dc7
2026-12-02 09:18:09 UTC  CROP  X01 X01_c01.jpg scan_box=622,1878,1217,1974 size=700x113 on=G03
2026-12-02 09:18:56 UTC  CROP-REFUSED  P21 used=24 cap=23
2026-12-02 09:20:55 UTC  APPLY  places=20 changed=7 page_sha256=85944bd37f033bda7af9767bb2b3c6fe01b6ab18350a0a497207801e00f20c36 answers_sha256=763ee340e67b789da5eb6e70ce32f66e9107cca1492d64e12ba0885ba9c31cf0 unknown_commands=0
2026-12-02 09:20:55 UTC  DONE  all conditions hold
2026-12-02 09:46:33 UTC  DONE  all conditions hold
2026-12-02 09:50:03 UTC  DONE  all conditions hold
```
