# How the run worked: P78_04_78_020

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P78_04_78_020

Page: cote 78, scan 20. Written by tools/done.py from out/progress.log, 2026-12-02 08:30:09 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 4 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:06:38 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=20
2026-12-02 08:07:17 UTC  CROP  P01 P01_c01.jpg scan_box=1443,80,1534,219 size=458x700
2026-12-02 08:07:17 UTC  CROP  P02 P02_c01.jpg scan_box=344,174,644,266 size=700x215
2026-12-02 08:07:18 UTC  CROP  P03 P03_c01.jpg scan_box=1026,176,1087,304 size=334x700
2026-12-02 08:07:18 UTC  CROP  P04 P04_c01.jpg scan_box=826,411,936,518 size=700x681
2026-12-02 08:07:18 UTC  CROP  P04 P04_c02.jpg scan_box=1201,1504,1401,1678 size=700x609 on=G04
2026-12-02 08:07:18 UTC  CROP  P05 P05_c01.jpg scan_box=949,440,1037,517 size=700x612
2026-12-02 08:07:18 UTC  CROP  P05 P05_c02.jpg scan_box=1357,444,1552,546 size=700x366
2026-12-02 08:07:18 UTC  CROP  P09 P09_c01.jpg scan_box=579,759,838,915 size=700x422
2026-12-02 08:07:18 UTC  CROP  P09 P09_c02.jpg scan_box=918,774,1388,924 size=700x223
2026-12-02 08:07:19 UTC  CROP  P10 P10_c01.jpg scan_box=491,898,602,1052 size=505x700
2026-12-02 08:07:19 UTC  CROP  P12 P12_c01.jpg scan_box=1312,955,1358,1013 size=555x700
2026-12-02 08:07:19 UTC  CROP  P13 P13_c01.jpg scan_box=1426,1015,1513,1138 size=495x700
2026-12-02 08:07:19 UTC  CROP  P14 P14_c01.jpg scan_box=1519,1040,1634,1111 size=700x432
2026-12-02 08:07:19 UTC  CROP  P16 P16_c01.jpg scan_box=1061,1089,1572,1164 size=700x103
2026-12-02 08:07:19 UTC  CROP  P17 P17_c01.jpg scan_box=1029,1404,1166,1462 size=700x296
2026-12-02 08:07:20 UTC  CROP  P19 P19_c01.jpg scan_box=1389,1407,1491,1463 size=700x384
2026-12-02 08:07:50 UTC  READINGS  places=13 letters=26 seen_sha256=fc41557d20b9569f1ad8189c156a8a7fed6d04c3af6a7760bcd864ca4a67f61b
2026-12-02 08:09:14 UTC  APPLY  places=13 changed=2 page_sha256=99ba58049f8139cb862b82fe71d24023328b8a1101524b391b9585e471b8b513 answers_sha256=e7c8a08ddc8e63f7244d9e91226e358fdbf986f5b299e46420b738c644488802 unknown_commands=0
2026-12-02 08:09:14 UTC  DONE  all conditions hold
2026-12-02 08:23:32 UTC  READINGS  places=13 letters=26 seen_sha256=4dba15b2f228dcd47c1eb110e27aebe413175bc13ff790f20a5380c2d2cbef1c
2026-12-02 08:23:32 UTC  APPLY  places=13 changed=2 page_sha256=99ba58049f8139cb862b82fe71d24023328b8a1101524b391b9585e471b8b513 answers_sha256=e7c8a08ddc8e63f7244d9e91226e358fdbf986f5b299e46420b738c644488802 unknown_commands=0
2026-12-02 08:23:32 UTC  DONE  all conditions hold
2026-12-02 08:30:09 UTC  DONE  all conditions hold
```
