# How the run worked: Q59_02_59_020

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q59_02_59_020

Page: cote 59, scan 20. Written by tools/done.py from out/progress.log, 2026-12-02 13:05:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 6 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 14 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 13 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:48:16 UTC  PLACES  places=19 pictures=4 his=0 placed_by_map=25
2026-12-02 12:49:50 UTC  CROP  P01 P01_c01.jpg scan_box=374,97,752,188 size=700x169
2026-12-02 12:49:50 UTC  CROP  P01 P01_c02.jpg scan_box=805,91,1104,182 size=700x213
2026-12-02 12:49:50 UTC  CROP  P02 P02_c01.jpg scan_box=495,200,790,275 size=700x178
2026-12-02 12:49:51 UTC  CROP  P02 P02_c02.jpg scan_box=793,181,1278,277 size=700x139
2026-12-02 12:49:51 UTC  CROP  P03 P03_c01.jpg scan_box=783,276,1094,357 size=700x182
2026-12-02 12:49:51 UTC  CROP  P05 P05_c01.jpg scan_box=524,376,657,440 size=700x337
2026-12-02 12:49:51 UTC  CROP  P06 P06_c01.jpg scan_box=936,348,1492,442 size=700x118
2026-12-02 12:49:52 UTC  CROP  P07 P07_c01.jpg scan_box=367,467,544,543 size=700x301
2026-12-02 12:49:52 UTC  CROP  P08 P08_c01.jpg scan_box=891,440,1132,509 size=700x200
2026-12-02 12:49:52 UTC  CROP  P10 P10_c01.jpg scan_box=942,734,1301,853 size=700x232
2026-12-02 12:49:53 UTC  CROP  P12 P12_c01.jpg scan_box=789,865,1074,918 size=700x130
2026-12-02 12:49:53 UTC  CROP  P14 P14_c01.jpg scan_box=1412,919,1612,997 size=700x273
2026-12-02 12:49:53 UTC  CROP  P15 P15_c01.jpg scan_box=563,1081,954,1201 size=700x215
2026-12-02 12:49:54 UTC  CROP  P15 P15_c02.jpg scan_box=961,1056,1398,1206 size=700x240
2026-12-02 12:49:54 UTC  CROP  P16 P16_c01.jpg scan_box=973,1221,1244,1285 size=700x165
2026-12-02 12:49:54 UTC  CROP  P18 P18_c01.jpg scan_box=347,1456,609,1559 size=700x275
2026-12-02 12:49:55 UTC  CROP  P19 P19_c01.jpg scan_box=973,1439,1172,1526 size=700x306
2026-12-02 12:49:55 UTC  CROP  P20 P20_c01.jpg scan_box=266,1638,539,1730 size=700x236
2026-12-02 12:49:55 UTC  CROP  P23 P23_c01.jpg scan_box=956,1746,1133,1807 size=700x241
2026-12-02 12:49:55 UTC  CROP  P24 P24_c01.jpg scan_box=838,1866,1065,1934 size=700x210
2026-12-02 12:49:56 UTC  CROP  P26 P26_c01.jpg scan_box=27,386,225,604 size=636x700 on=G01
2026-12-02 12:49:56 UTC  CROP  X01 X01_c01.jpg scan_box=616,951,757,1049 size=700x487 on=G02
2026-12-02 12:51:58 UTC  READINGS  places=19 letters=38 seen_sha256=f99addc06c41325d7901b8536093e3a6ad6bb0431db45f32416f69b1db3ec640
2026-12-02 12:53:30 UTC  CROP  P20 P20_c02.jpg scan_box=1291,1544,1406,1604 size=700x365
2026-12-02 12:53:30 UTC  CROP  P02 P02_c03.jpg scan_box=648,202,740,275 size=700x555
2026-12-02 12:55:36 UTC  READINGS  places=19 letters=38 seen_sha256=20a9e03cd44eed4b5b4ee21588c24e7191ad8ec17ebdaaab25bc9c0c80bf8525
2026-12-02 12:55:37 UTC  APPLY  places=19 changed=6 page_sha256=c98129519645e89fd2cd548998c4fce2b3954182ff7f7217b286f73d3d4847a9 answers_sha256=83a22d93b583f1de78cf0c1d0bfe4c189e6da2d8549ec9e8309ad7e82f65ddff unknown_commands=1
2026-12-02 12:55:37 UTC  DONE  all conditions hold
2026-12-02 12:56:15 UTC  APPLY  places=19 changed=6 page_sha256=176a734b0df21d0ec2a32c0241a4a8f16e0d273294dad0278e950d782f9d97c4 answers_sha256=7f244a55e14b3ea9a4fb9840c1871f92e60ba7267e59b395d5dc173abcd6e87e unknown_commands=0
2026-12-02 12:56:15 UTC  DONE  all conditions hold
2026-12-02 13:05:00 UTC  DONE  all conditions hold
```
