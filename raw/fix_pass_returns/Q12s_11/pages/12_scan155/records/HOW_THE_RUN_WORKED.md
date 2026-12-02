# How the run worked: Q12s_11_12_155

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q12s_11_12_155

Page: cote 12, scan 155. Written by tools/done.py from out/progress.log, 2026-12-02 15:58:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:53:16 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=19
2026-12-02 15:54:14 UTC  CROP  P02 P02_c01.jpg scan_box=266,269,463,364 size=700x338
2026-12-02 15:54:14 UTC  CROP  P03 P03_c01.jpg scan_box=881,349,937,409 size=653x700
2026-12-02 15:54:14 UTC  CROP  P04 P04_c01.jpg scan_box=268,477,423,550 size=700x330
2026-12-02 15:54:14 UTC  CROP  P05 P05_c01.jpg scan_box=610,463,707,529 size=700x476
2026-12-02 15:54:14 UTC  CROP  P12 P12_c01.jpg scan_box=1424,892,1526,943 size=700x350
2026-12-02 15:54:14 UTC  CROP  P13 P13_c01.jpg scan_box=457,1037,787,1162 size=700x265
2026-12-02 15:54:15 UTC  CROP  P13 P13_c02.jpg scan_box=774,1020,1207,1138 size=700x191
2026-12-02 15:54:15 UTC  CROP  P15 P15_c01.jpg scan_box=978,1253,1333,1361 size=700x213
2026-12-02 15:54:15 UTC  CROP  P19 P19_c01.jpg scan_box=344,1897,728,2005 size=700x197
2026-12-02 15:54:15 UTC  CROP  P19 P19_c02.jpg scan_box=631,1869,930,1987 size=700x276
2026-12-02 15:54:15 UTC  CROP  P20 P20_c01.jpg scan_box=0,1132,191,1301 size=700x619 on=G02
2026-12-02 15:54:15 UTC  CROP  P22 P22_c01.jpg scan_box=1160,1828,1568,1911 size=700x142 on=G04
2026-12-02 15:54:15 UTC  CROP  P22 P22_c02.jpg scan_box=1404,1886,1674,1956 size=700x181 on=G04
2026-12-02 15:55:09 UTC  CROP  X01 X01_c01.jpg scan_box=21,1444,244,1652 size=700x653 on=G03
2026-12-02 15:55:35 UTC  READINGS  places=10 letters=12 seen_sha256=fc25c8533e4862bfcb5abc3438c62eae92da2526aaf6b3b011e8989caee61b25
2026-12-02 15:57:19 UTC  CROP  X02 X02_c01.jpg scan_box=1005,1665,1337,1734 size=700x145 on=G04
2026-12-02 15:58:41 UTC  APPLY  places=10 changed=9 page_sha256=a59cedfa17b9f8a60359dc17bc425236360a1ad03521ffed24397505232634f7 answers_sha256=5c4b9c57ef095283a59c5d5e40b3ece7eafd2275d74903bb01e2e9ee453cf6ef unknown_commands=0
2026-12-02 15:58:41 UTC  DONE  all conditions hold
```
