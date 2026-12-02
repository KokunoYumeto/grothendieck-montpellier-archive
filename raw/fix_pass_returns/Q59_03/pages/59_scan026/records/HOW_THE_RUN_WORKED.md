# How the run worked: Q59_03_59_026

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q59_03_59_026

Page: cote 59, scan 26. Written by tools/done.py from out/progress.log, 2026-12-02 13:13:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 9 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:06:21 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=32
2026-12-02 13:07:21 UTC  CROP  P01 P01_c01.jpg scan_box=534,72,964,156 size=700x137
2026-12-02 13:07:21 UTC  CROP  P09 P09_c01.jpg scan_box=885,728,950,777 size=700x528
2026-12-02 13:07:21 UTC  CROP  P10 P10_c01.jpg scan_box=1328,805,1412,867 size=700x517
2026-12-02 13:07:22 UTC  CROP  P14 P14_c01.jpg scan_box=831,961,1121,1052 size=700x220
2026-12-02 13:07:22 UTC  CROP  P17 P17_c01.jpg scan_box=1116,1206,1283,1304 size=700x411
2026-12-02 13:07:22 UTC  CROP  P20 P20_c01.jpg scan_box=958,1312,1200,1384 size=700x208
2026-12-02 13:07:22 UTC  CROP  P21 P21_c01.jpg scan_box=1330,1327,1482,1379 size=700x239 on=G05
2026-12-02 13:07:23 UTC  CROP  P23 P23_c01.jpg scan_box=196,1508,749,1648 size=700x177
2026-12-02 13:07:23 UTC  CROP  P24 P24_c01.jpg scan_box=630,1544,742,1618 size=700x462
2026-12-02 13:07:23 UTC  CROP  P26 P26_c01.jpg scan_box=1070,1604,1364,1683 size=700x188
2026-12-02 13:07:23 UTC  CROP  P28 P28_c01.jpg scan_box=329,1839,465,1902 size=700x324
2026-12-02 13:07:24 UTC  CROP  P29 P29_c01.jpg scan_box=516,1814,604,1896 size=700x652
2026-12-02 13:07:24 UTC  CROP  P31 P31_c01.jpg scan_box=839,1837,1212,1992 size=700x291
2026-12-02 13:07:24 UTC  CROP  P32 P32_c01.jpg scan_box=1171,1833,1313,1994 size=617x700
2026-12-02 13:09:04 UTC  READINGS  places=14 letters=28 seen_sha256=869197906aeb78437cc8b5e33e00aed0921b205ae0e757d2c2d2cd319e1f5b1e
2026-12-02 13:12:17 UTC  APPLY  places=14 changed=8 page_sha256=a9dcbe0d0098ff6fd985fd94332c171e7e489ef49349632dab0b7ba59a80c677 answers_sha256=b840880e6474958319df6f3a56bf4b2d7ee32b2bee064f06632fa6a7078e8fb5 unknown_commands=0
2026-12-02 13:12:18 UTC  DONE  all conditions hold
2026-12-02 13:13:43 UTC  DONE  all conditions hold
```
