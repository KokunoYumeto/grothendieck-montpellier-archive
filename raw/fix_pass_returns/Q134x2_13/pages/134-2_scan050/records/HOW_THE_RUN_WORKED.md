# How the run worked: Q134x2_13_134-2_050

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_13_134-2_050

Page: cote 134-2, scan 50. Written by tools/done.py from out/progress.log, 2026-12-02 08:53:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 10 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 11 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:41:09 UTC  PLACES  places=19 pictures=7 his=0 placed_by_map=29
2026-12-02 08:42:10 UTC  CROP  P01 P01_c01.jpg scan_box=1118,212,1185,271 size=700x616
2026-12-02 08:42:10 UTC  CROP  P03 P03_c01.jpg scan_box=1400,321,1610,418 size=700x323
2026-12-02 08:42:10 UTC  CROP  P05 P05_c01.jpg scan_box=342,470,427,542 size=700x593
2026-12-02 08:42:10 UTC  CROP  P06 P06_c01.jpg scan_box=215,536,503,609 size=700x177
2026-12-02 08:42:10 UTC  CROP  P09 P09_c01.jpg scan_box=204,742,270,802 size=700x636
2026-12-02 08:42:11 UTC  CROP  P11 P11_c01.jpg scan_box=1188,743,1332,811 size=700x331
2026-12-02 08:42:11 UTC  CROP  P13 P13_c01.jpg scan_box=485,867,589,931 size=700x431
2026-12-02 08:42:11 UTC  CROP  P14 P14_c01.jpg scan_box=597,863,808,946 size=700x275
2026-12-02 08:42:11 UTC  CROP  P15 P15_c01.jpg scan_box=831,879,945,958 size=700x485
2026-12-02 08:42:11 UTC  CROP  P16 P16_c01.jpg scan_box=1275,931,1413,1026 size=700x482
2026-12-02 08:42:11 UTC  CROP  P18 P18_c01.jpg scan_box=697,1107,878,1170 size=700x244
2026-12-02 08:42:11 UTC  CROP  P22 P22_c01.jpg scan_box=1119,1432,1187,1502 size=680x700
2026-12-02 08:42:12 UTC  CROP  P24 P24_c01.jpg scan_box=1375,1501,1459,1570 size=700x575
2026-12-02 08:42:12 UTC  CROP  P25 P25_c01.jpg scan_box=759,1562,834,1635 size=700x681
2026-12-02 08:42:12 UTC  CROP  P26 P26_c01.jpg scan_box=311,1683,470,1763 size=700x352
2026-12-02 08:42:12 UTC  CROP  P30 P30_c01.jpg scan_box=23,287,196,667 size=319x700 on=page.jpg
2026-12-02 08:42:12 UTC  CROP  P10 P10_c01.jpg scan_box=705,737,855,821 size=700x392 on=G03
2026-12-02 08:43:50 UTC  READINGS  places=19 letters=37 seen_sha256=d8f540649add679089ab5757002f2f27ee6597dfe373b6a701cc7942c8f4f2c3
2026-12-02 08:46:00 UTC  CROP  P16 P16_c02.jpg scan_box=1054,967,1302,1028 size=700x172 on=G04
2026-12-02 08:46:00 UTC  CROP  X01 X01_c01.jpg scan_box=766,15,906,128 size=700x565 on=page.jpg
2026-12-02 08:46:01 UTC  CROP  X02 X02_c01.jpg scan_box=720,737,797,809 size=700x655 on=G03
2026-12-02 08:49:08 UTC  APPLY  places=19 changed=7 page_sha256=31a1140bd0e7207050d5206f912d5c217adb63feed79d092b44fa0f99a641fa1 answers_sha256=9edab33e6b29db80ab88e07d8476569455f69513f75a47242a431198ba58e9ab unknown_commands=0
2026-12-02 08:49:08 UTC  DONE  all conditions hold
2026-12-02 08:52:05 UTC  APPLY  places=19 changed=7 page_sha256=31a1140bd0e7207050d5206f912d5c217adb63feed79d092b44fa0f99a641fa1 answers_sha256=f800b131468d48100ad3bf9b9b496d41b282b989aa38d6bdedd41050a0b3f6e2 unknown_commands=0
2026-12-02 08:52:05 UTC  DONE  all conditions hold
2026-12-02 08:53:28 UTC  DONE  all conditions hold
```
