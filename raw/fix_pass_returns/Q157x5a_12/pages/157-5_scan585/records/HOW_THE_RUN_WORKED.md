# How the run worked: Q157x5a_12_157-5_585

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_12_157-5_585

Page: cote 157-5, scan 585. Written by tools/done.py from out/progress.log, 2026-12-03 16:00:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 8 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:31:08 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=11
2026-12-03 15:32:01 UTC  CROP  P01 P01_c01.jpg scan_box=1073,38,1280,135 size=700x328
2026-12-03 15:32:02 UTC  CROP  P02 P02_c01.jpg scan_box=1333,660,1618,758 size=700x241
2026-12-03 15:32:02 UTC  CROP  P02 P02_c02.jpg scan_box=356,607,907,698 size=700x116
2026-12-03 15:32:02 UTC  CROP  P03 P03_c01.jpg scan_box=1339,718,1665,855 size=700x294
2026-12-03 15:32:02 UTC  CROP  P04 P04_c01.jpg scan_box=639,800,1051,908 size=700x183
2026-12-03 15:32:03 UTC  CROP  P05 P05_c01.jpg scan_box=1049,808,1491,929 size=700x192
2026-12-03 15:32:03 UTC  CROP  P06 P06_c01.jpg scan_box=219,945,327,1050 size=700x681
2026-12-03 15:32:03 UTC  CROP  P08 P08_c01.jpg scan_box=217,1289,363,1426 size=700x657
2026-12-03 15:32:03 UTC  CROP  P09 P09_c01.jpg scan_box=1082,1579,1301,1673 size=700x300
2026-12-03 15:32:03 UTC  CROP  P10 P10_c01.jpg scan_box=787,1679,1426,1812 size=700x146
2026-12-03 15:32:04 UTC  CROP  P11 P11_c01.jpg scan_box=236,1941,334,2063 size=562x700
2026-12-03 15:32:04 UTC  CROP  P14 P14_c01.jpg scan_box=1338,683,1662,871 size=700x406
2026-12-03 15:32:04 UTC  CROP  P16 P16_c01.jpg scan_box=15,1977,236,2337 size=430x700
2026-12-03 15:32:48 UTC  CROP  P06 P06_c02.jpg scan_box=359,1017,585,1137 size=700x372
2026-12-03 15:32:48 UTC  CROP  P03 P03_c02.jpg scan_box=756,794,1305,882 size=700x112
2026-12-03 15:33:41 UTC  READINGS  places=12 letters=12 seen_sha256=f32126972f2d0c0c5839ff65f82cf3ee4d884ef5475048059d70cff68131f0ea
2026-12-03 15:37:11 UTC  APPLY  places=12 changed=9 page_sha256=446f2b2655546a288cbafe2d673688668f6946393a46a1595b09fa5e7103e7b8 answers_sha256=313c7f1d5cf4f928be1e604cd62321c102d1a81d16356eb811befe23292e3a63 unknown_commands=0
2026-12-03 15:37:12 UTC  DONE  all conditions hold
2026-12-03 16:00:42 UTC  DONE  all conditions hold
```
