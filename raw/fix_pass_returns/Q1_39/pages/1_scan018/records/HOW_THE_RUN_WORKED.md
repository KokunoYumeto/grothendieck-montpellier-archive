# How the run worked: Q1_39_1_018

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q1_39_1_018

Page: cote 1, scan 18. Written by tools/done.py from out/progress.log, 2026-12-02 09:38:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 6 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 4 |
| open | 7 |

| decided by | places |
|---|---|
| HIS | 1 |
| INK | 5 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 9 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 8 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:44:50 UTC  PLACES  places=18 pictures=4 his=6 placed_by_map=18
2026-12-02 08:46:36 UTC  CROP  P01 P01_c01.jpg scan_box=167,53,728,145 size=700x115
2026-12-02 08:46:36 UTC  CROP  P02 P02_c01.jpg scan_box=1114,84,1410,153 size=700x163
2026-12-02 08:46:36 UTC  CROP  P03 P03_c01.jpg scan_box=207,147,483,211 size=700x162
2026-12-02 08:46:36 UTC  CROP  P04 P04_c01.jpg scan_box=498,141,736,225 size=700x247
2026-12-02 08:46:36 UTC  CROP  P05 P05_c01.jpg scan_box=399,330,867,426 size=700x144
2026-12-02 08:46:37 UTC  CROP  P06 P06_c01.jpg scan_box=1266,330,1471,456 size=700x430
2026-12-02 08:46:37 UTC  CROP  P07 P07_c01.jpg scan_box=907,407,1632,506 size=700x96
2026-12-02 08:46:37 UTC  CROP  P08 P08_c01.jpg scan_box=691,517,1054,589 size=700x139
2026-12-02 08:46:37 UTC  CROP  P09 P09_c01.jpg scan_box=777,596,1125,676 size=700x161
2026-12-02 08:46:37 UTC  CROP  P09 P09_c02.jpg scan_box=1382,609,1641,673 size=700x173
2026-12-02 08:46:38 UTC  CROP  P11 P11_c01.jpg scan_box=280,773,851,849 size=700x93
2026-12-02 08:46:38 UTC  CROP  P12 P12_c01.jpg scan_box=750,859,1086,925 size=700x138
2026-12-02 08:46:38 UTC  CROP  P14 P14_c01.jpg scan_box=731,1025,1323,1171 size=700x173
2026-12-02 08:46:38 UTC  CROP  P15 P15_c01.jpg scan_box=339,1243,547,1313 size=700x236
2026-12-02 08:46:38 UTC  CROP  P16 P16_c01.jpg scan_box=1416,1232,1508,1313 size=700x616
2026-12-02 08:46:38 UTC  CROP  P17 P17_c01.jpg scan_box=329,1333,927,1397 size=700x75
2026-12-02 08:46:38 UTC  CROP  P18 P18_c01.jpg scan_box=371,1537,669,1624 size=700x204
2026-12-02 08:48:30 UTC  READINGS  places=18 letters=36 seen_sha256=96dbe9a5021cc1f0c0b93ff31391f3efa512cd875e5796e5b5f3d161371e51b2
2026-12-02 08:51:09 UTC  CROP  X01 X01_c01.jpg scan_box=616,1372,767,1438 size=700x306 on=G03
2026-12-02 08:53:13 UTC  APPLY  places=18 changed=9 page_sha256=a5267bd01df7cd2d42bf38ec9bd10e1fd4b67c1284ceaa7a9b14a78c40f2e9b4 answers_sha256=e26ac819d47cd2a66a38a2318255d3e324fecda99e92c812fcadb7e2190d8051 unknown_commands=0
2026-12-02 08:53:13 UTC  DONE  all conditions hold
2026-12-02 09:38:42 UTC  DONE  all conditions hold
```
