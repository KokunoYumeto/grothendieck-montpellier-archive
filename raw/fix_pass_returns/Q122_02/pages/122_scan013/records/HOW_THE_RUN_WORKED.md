# How the run worked: Q122_02_122_013

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q122_02_122_013

Page: cote 122, scan 13. Written by tools/done.py from out/progress.log, 2026-12-02 13:02:04 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 9 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:09:10 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=10
2026-12-02 12:10:54 UTC  CROP  P01 P01_c01.jpg scan_box=812,127,1043,215 size=700x267
2026-12-02 12:10:54 UTC  CROP  P02 P02_c01.jpg scan_box=720,504,835,573 size=700x420
2026-12-02 12:10:54 UTC  CROP  P03 P03_c01.jpg scan_box=246,587,592,657 size=700x142
2026-12-02 12:10:55 UTC  CROP  P04 P04_c01.jpg scan_box=568,634,644,772 size=386x700
2026-12-02 12:10:55 UTC  CROP  P05 P05_c01.jpg scan_box=843,616,918,768 size=345x700
2026-12-02 12:10:55 UTC  CROP  P06 P06_c01.jpg scan_box=1111,777,1241,847 size=700x377
2026-12-02 12:10:55 UTC  CROP  P07 P07_c01.jpg scan_box=609,1201,685,1337 size=391x700
2026-12-02 12:10:56 UTC  CROP  P08 P08_c01.jpg scan_box=1028,1187,1126,1332 size=473x700
2026-12-02 12:10:56 UTC  CROP  P09 P09_c01.jpg scan_box=1007,1148,1240,1339 size=700x574 on=page.jpg
2026-12-02 12:10:56 UTC  CROP  P10 P10_c01.jpg scan_box=349,1580,782,1659 size=700x128
2026-12-02 12:10:56 UTC  CROP  P12 P12_c01.jpg scan_box=106,671,412,801 size=700x297
2026-12-02 12:11:45 UTC  READINGS  places=10 letters=19 seen_sha256=a445d921aa078c58206f75226f3b7653c22c84d8ca95158991d2d1f0b8bbcd7c
2026-12-02 12:12:54 UTC  CROP  P08 P08_c02.jpg scan_box=614,1208,679,1330 size=373x700
2026-12-02 12:13:57 UTC  APPLY  places=10 changed=3 page_sha256=d9aec89b585e2275c2c2a1ae87bbde28633366aae078924a44619ea7c48888ff answers_sha256=7de8c1933c0c76a7edbd3307d3d6dad080a969d69e7431b343f0a48641f2cf26 unknown_commands=0
2026-12-02 12:13:58 UTC  DONE  all conditions hold
2026-12-02 13:02:04 UTC  DONE  all conditions hold
```
