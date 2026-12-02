# How the run worked: Q23_04_23_037

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q23_04_23_037

Page: cote 23, scan 37. Written by tools/done.py from out/progress.log, 2026-12-02 09:47:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 6 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 2 |
| low | 4 |
| medium | 6 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:20:09 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=9
2026-12-02 09:21:35 UTC  CROP  P01 P01_c01.jpg scan_box=1038,72,1130,158 size=700x654
2026-12-02 09:21:36 UTC  CROP  P02 P02_c01.jpg scan_box=1061,548,1511,626 size=700x121 on=G03
2026-12-02 09:21:36 UTC  CROP  P02 P02_c02.jpg scan_box=1603,480,2076,628 size=700x219 on=G03
2026-12-02 09:21:36 UTC  CROP  P03 P03_c01.jpg scan_box=628,675,741,742 size=700x415
2026-12-02 09:21:36 UTC  CROP  P04 P04_c01.jpg scan_box=1031,620,1593,719 size=700x123
2026-12-02 09:21:36 UTC  CROP  P05 P05_c01.jpg scan_box=225,767,538,902 size=700x302 on=G04
2026-12-02 09:21:37 UTC  CROP  P06 P06_c01.jpg scan_box=978,1020,1190,1131 size=700x367
2026-12-02 09:21:37 UTC  CROP  P06 P06_c02.jpg scan_box=471,1080,652,1309 size=553x700
2026-12-02 09:21:37 UTC  CROP  P07 P07_c01.jpg scan_box=935,1247,1180,1304 size=700x163
2026-12-02 09:21:37 UTC  CROP  P08 P08_c01.jpg scan_box=817,1283,1435,1343 size=700x68
2026-12-02 09:21:37 UTC  CROP  P09 P09_c01.jpg scan_box=968,1321,1457,1492 size=700x245
2026-12-02 09:21:38 UTC  CROP  P09 P09_c02.jpg scan_box=1518,1341,2001,1492 size=700x219
2026-12-02 09:21:38 UTC  CROP  P10 P10_c01.jpg scan_box=101,159,663,411 size=700x314 on=G02
2026-12-02 09:21:38 UTC  CROP  P11 P11_c01.jpg scan_box=62,533,699,707 size=700x191 on=G03
2026-12-02 09:21:38 UTC  CROP  P13 P13_c01.jpg scan_box=210,771,548,948 size=700x367 on=G04
2026-12-02 09:23:23 UTC  CROP  P11 P11_c02.jpg scan_box=65,558,305,649 size=700x265 on=G03
2026-12-02 09:23:58 UTC  READINGS  places=12 letters=21 seen_sha256=e87f8bce4eba7f8bbf6f267e8acb568652e5dab5df7cf230541f41dfd8c9e3e3
2026-12-02 09:27:53 UTC  CROP  X01 X01_c01.jpg scan_box=656,728,1325,874 size=700x153 on=G04
2026-12-02 09:28:35 UTC  CROP  X02 X02_c01.jpg scan_box=227,689,336,803 size=669x700 on=G03
2026-12-02 09:29:56 UTC  APPLY  places=12 changed=9 page_sha256=da2d7f1082d575db6d1d0d33352c038f753dce3de850f35e0d4300e2dde4019e answers_sha256=d7cca7326a66022b78485501f3f8b7b514975573f3fde1cf6e83809edac30822 unknown_commands=0
2026-12-02 09:29:56 UTC  DONE  all conditions hold
2026-12-02 09:43:54 UTC  DONE  all conditions hold
2026-12-02 09:47:14 UTC  DONE  all conditions hold
```
