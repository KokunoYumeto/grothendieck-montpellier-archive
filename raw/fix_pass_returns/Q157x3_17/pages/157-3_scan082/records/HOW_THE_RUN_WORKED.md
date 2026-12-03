# How the run worked: Q157x3_17_157-3_082

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_17_157-3_082

Page: cote 157-3, scan 82. Written by tools/done.py from out/progress.log, 2026-12-03 18:40:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:11:00 UTC  PLACES  places=11 pictures=3 his=0 placed_by_map=19
2026-12-03 18:11:46 UTC  CROP  P01 P01_c01.jpg scan_box=715,43,800,113 size=700x576
2026-12-03 18:11:47 UTC  CROP  P02 P02_c01.jpg scan_box=1247,117,1372,175 size=700x325
2026-12-03 18:11:47 UTC  CROP  P03 P03_c01.jpg scan_box=1378,92,1573,184 size=700x330
2026-12-03 18:11:47 UTC  CROP  P04 P04_c01.jpg scan_box=516,297,631,385 size=700x536
2026-12-03 18:11:48 UTC  CROP  P05 P05_c01.jpg scan_box=824,478,1154,568 size=700x191
2026-12-03 18:11:48 UTC  CROP  P07 P07_c01.jpg scan_box=693,984,965,1162 size=700x458
2026-12-03 18:11:49 UTC  CROP  P08 P08_c01.jpg scan_box=1354,955,1452,1015 size=700x429
2026-12-03 18:11:49 UTC  CROP  P10 P10_c01.jpg scan_box=260,1364,398,1442 size=700x396
2026-12-03 18:11:50 UTC  CROP  P11 P11_c01.jpg scan_box=826,1609,1576,1770 size=700x150
2026-12-03 18:11:50 UTC  CROP  P15 P15_c01.jpg scan_box=779,2040,875,2129 size=700x649
2026-12-03 18:11:51 UTC  CROP  P18 P18_c01.jpg scan_box=614,2104,902,2198 size=700x228
2026-12-03 18:12:49 UTC  READINGS  places=11 letters=11 seen_sha256=8531cb88f957230b573a6a7e3e4ceb00e23630faff9ecd589e631d4f47a3bd3f
2026-12-03 18:14:14 UTC  CROP  P04 P04_c02.jpg scan_box=853,195,946,303 size=603x700
2026-12-03 18:14:15 UTC  CROP  P14 P14_c01.jpg scan_box=1107,1818,1333,1922 size=700x322
2026-12-03 18:14:15 UTC  CROP  P19 P19_c01.jpg scan_box=721,2260,1023,2328 size=700x158
2026-12-03 18:15:27 UTC  APPLY  places=11 changed=8 page_sha256=fa049c2be88dede422c993b0fea29e12d8f130c98d36f523b8bd3dabb22bedca answers_sha256=5730baa9efaa1a79e35e5038040f003f799b2393c38d4932f8e4b0c519ba84a3 unknown_commands=0
2026-12-03 18:15:27 UTC  DONE  all conditions hold
2026-12-03 18:38:17 UTC  CROP  X01 X01_c01.jpg scan_box=1143,1704,1396,1820 size=700x321 on=G03
2026-12-03 18:38:18 UTC  CROP  X02 X02_c01.jpg scan_box=659,1835,938,1931 size=700x241 on=G03
2026-12-03 18:39:13 UTC  APPLY  places=11 changed=12 page_sha256=1fdfdeb540e0e60f41660cc80cc51082882a2637f731f854e8914f5904d10e7a answers_sha256=065ff6a67d2ab009ae09d8237f90e483849f9bd1dd6f9f906688757b17d44f82 unknown_commands=0
2026-12-03 18:39:13 UTC  DONE  all conditions hold
2026-12-03 18:40:49 UTC  DONE  all conditions hold
```
