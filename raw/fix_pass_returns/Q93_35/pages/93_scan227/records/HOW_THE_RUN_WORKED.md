# How the run worked: Q93_35_93_227

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_35_93_227

Page: cote 93, scan 227. Written by tools/done.py from out/progress.log, 2026-12-02 19:15:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 18:52:01 UTC  PLACES  places=8 pictures=6 his=0 placed_by_map=14
2026-12-02 18:53:13 UTC  CROP  P03 P03_c01.jpg scan_box=1259,446,1606,534 size=700x178
2026-12-02 18:53:13 UTC  CROP  P04 P04_c01.jpg scan_box=275,674,463,750 size=700x283
2026-12-02 18:53:14 UTC  CROP  P05 P05_c01.jpg scan_box=783,747,1063,837 size=700x225
2026-12-02 18:53:14 UTC  CROP  P06 P06_c01.jpg scan_box=258,913,436,996 size=700x326
2026-12-02 18:53:15 UTC  CROP  P07 P07_c01.jpg scan_box=451,1271,790,1360 size=700x184
2026-12-02 18:53:15 UTC  CROP  P10 P10_c01.jpg scan_box=871,1498,1072,1567 size=700x240
2026-12-02 18:53:16 UTC  CROP  P13 P13_c01.jpg scan_box=742,1728,991,1870 size=700x399
2026-12-02 18:53:17 UTC  CROP  P14 P14_c01.jpg scan_box=334,1939,769,2054 size=700x185
2026-12-02 18:53:18 UTC  CROP  X01 X01_c01.jpg scan_box=1281,112,1419,223 size=700x563 on=G01
2026-12-02 18:53:18 UTC  CROP  X02 X02_c01.jpg scan_box=1403,1638,1517,1698 size=700x368 on=G04
2026-12-02 18:54:12 UTC  CROP  P05 P05_c02.jpg scan_box=460,772,626,870 size=700x413
2026-12-02 18:54:30 UTC  READINGS  places=8 letters=15 seen_sha256=eb5977a2a5a524217f7223afb0014d35957a5b9497a9ee9fb3b69b72dfdb9d93
2026-12-02 18:55:24 UTC  CROP  X03 X03_c01.jpg scan_box=701,1170,802,1247 size=700x534 on=G04
2026-12-02 18:56:26 UTC  APPLY  places=8 changed=5 page_sha256=466de5bca281ca90c88a5c04b690639027a0a15e107c8b462a64e91eb056066c answers_sha256=5c76d920edb87507fc8e484f57ebc8aa97b76108a446edeb8e42168ee71f004b unknown_commands=0
2026-12-02 18:56:27 UTC  DONE  all conditions hold
2026-12-02 19:02:06 UTC  APPLY  places=8 changed=4 page_sha256=42d307a6a9074c2f709e7f72430f1d7572b6088a5a0e86a55edf96071ca884b4 answers_sha256=5c76d920edb87507fc8e484f57ebc8aa97b76108a446edeb8e42168ee71f004b unknown_commands=0
2026-12-02 19:02:06 UTC  DONE  all conditions hold
2026-12-02 19:15:10 UTC  DONE  all conditions hold
```
