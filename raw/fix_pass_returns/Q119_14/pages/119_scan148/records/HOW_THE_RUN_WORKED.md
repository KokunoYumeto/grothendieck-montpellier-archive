# How the run worked: Q119_14_119_148

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q119_14_119_148

Page: cote 119, scan 148. Written by tools/done.py from out/progress.log, 2026-12-02 19:57:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 5 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 7 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 11 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| changed, without a close-up | 1 |
| kept, on a close-up | 5 |
| kept, without a close-up | 2 |

Changed without a close-up: P02 (none (G01 x0.92)).

## The log

```
2026-12-02 19:48:51 UTC  PLACES  places=19 pictures=6 his=0 placed_by_map=25
2026-12-02 19:51:02 UTC  CROP  P03 P03_c01.jpg scan_box=941,132,1455,262 size=700x177
2026-12-02 19:51:03 UTC  CROP  P04 P04_c01.jpg scan_box=772,259,1113,336 size=700x158
2026-12-02 19:51:04 UTC  CROP  P05 P05_c01.jpg scan_box=1194,257,1518,331 size=700x160
2026-12-02 19:51:04 UTC  CROP  P06 P06_c01.jpg scan_box=1230,360,1431,407 size=700x164
2026-12-02 19:51:05 UTC  CROP  P07 P07_c01.jpg scan_box=1027,437,1167,494 size=700x285
2026-12-02 19:51:05 UTC  CROP  P08 P08_c01.jpg scan_box=318,596,604,668 size=700x176
2026-12-02 19:51:06 UTC  CROP  P09 P09_c01.jpg scan_box=1363,532,1464,640 size=655x700
2026-12-02 19:51:07 UTC  CROP  P10 P10_c01.jpg scan_box=1153,623,1458,695 size=700x165
2026-12-02 19:51:07 UTC  CROP  P11 P11_c01.jpg scan_box=444,683,664,756 size=700x232
2026-12-02 19:51:08 UTC  CROP  P14 P14_c01.jpg scan_box=950,902,1277,1002 size=700x214
2026-12-02 19:51:09 UTC  CROP  P16 P16_c01.jpg scan_box=429,1036,507,1106 size=700x628
2026-12-02 19:51:09 UTC  CROP  P19 P19_c01.jpg scan_box=1137,1238,1662,1363 size=700x167
2026-12-02 19:51:10 UTC  CROP  P19 P19_c02.jpg scan_box=454,1342,937,1459 size=700x170
2026-12-02 19:51:10 UTC  CROP  P24 P24_c01.jpg scan_box=211,1720,303,1787 size=700x510
2026-12-02 19:51:11 UTC  CROP  P25 P25_c01.jpg scan_box=214,1805,480,1861 size=700x147
2026-12-02 19:51:12 UTC  CROP  P26 P26_c01.jpg scan_box=14,658,268,1078 size=423x700 on=page.jpg
2026-12-02 19:51:13 UTC  CROP  P27 P27_c01.jpg scan_box=37,654,294,825 size=700x466
2026-12-02 19:51:13 UTC  CROP  X01 X01_c01.jpg scan_box=231,862,416,944 size=700x310 on=G03
2026-12-02 19:52:28 UTC  READINGS  places=19 letters=36 seen_sha256=3f6ae1d82cc6e4e78214783b69374b89989f1fe9825cd7eb275f7547ebaa87c5
2026-12-02 19:54:39 UTC  CROP  P26 P26_c02.jpg scan_box=1413,678,1647,756 size=700x233 on=G02
2026-12-02 19:54:39 UTC  CROP  P10 P10_c02.jpg scan_box=1252,626,1346,698 size=700x536
2026-12-02 19:54:40 UTC  CROP  P27 P27_c02.jpg scan_box=236,658,293,717 size=676x700
2026-12-02 19:57:00 UTC  APPLY  places=19 changed=12 page_sha256=71d723188c4d83b7d98376dcb54fb23910ad08f1c66ce8fab5b401f45a191fad answers_sha256=0ac88699f9b4e515401bb5c5f9240afe8dd68cff6ffaa12290e3198222f208f5 unknown_commands=0
2026-12-02 19:57:01 UTC  DONE  all conditions hold
```
