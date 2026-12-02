# How the run worked: Q67_06_67_035

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q67_06_67_035

Page: cote 67, scan 35. Written by tools/done.py from out/progress.log, 2026-12-02 12:14:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 7 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 8 |
| low | 4 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:36:53 UTC  PLACES  places=16 pictures=6 his=0 placed_by_map=28
2026-12-02 11:37:43 UTC  CROP  P01 P01_c01.jpg scan_box=517,109,668,185 size=700x352
2026-12-02 11:37:43 UTC  CROP  P03 P03_c01.jpg scan_box=606,271,904,362 size=700x214
2026-12-02 11:37:43 UTC  CROP  P04 P04_c01.jpg scan_box=863,514,1177,585 size=700x158
2026-12-02 11:37:44 UTC  CROP  P07 P07_c01.jpg scan_box=151,1091,311,1175 size=700x368
2026-12-02 11:37:44 UTC  CROP  P09 P09_c01.jpg scan_box=150,1197,740,1290 size=700x110
2026-12-02 11:37:44 UTC  CROP  P11 P11_c01.jpg scan_box=327,1284,886,1402 size=700x148
2026-12-02 11:37:44 UTC  CROP  P11 P11_c02.jpg scan_box=335,1378,880,1462 size=700x108
2026-12-02 11:37:44 UTC  CROP  P11 P11_c03.jpg scan_box=870,1319,1150,1450 size=700x328
2026-12-02 11:37:45 UTC  CROP  P12 P12_c01.jpg scan_box=1534,1521,1756,1617 size=700x303
2026-12-02 11:37:45 UTC  CROP  P13 P13_c01.jpg scan_box=595,1624,886,1713 size=700x214
2026-12-02 11:37:45 UTC  CROP  P14 P14_c01.jpg scan_box=982,1609,1310,1701 size=700x196
2026-12-02 11:37:45 UTC  CROP  P15 P15_c01.jpg scan_box=1047,1728,1419,1841 size=700x213
2026-12-02 11:37:45 UTC  CROP  P19 P19_c01.jpg scan_box=177,2137,329,2216 size=700x364
2026-12-02 11:37:45 UTC  CROP  P23 P23_c01.jpg scan_box=1597,2356,1750,2425 size=700x316
2026-12-02 11:37:46 UTC  CROP  P24 P24_c01.jpg scan_box=544,2455,755,2539 size=700x279
2026-12-02 11:37:46 UTC  CROP  P26 P26_c01.jpg scan_box=204,2837,354,2915 size=700x364
2026-12-02 11:37:46 UTC  CROP  P27 P27_c01.jpg scan_box=760,2807,959,2911 size=700x366
2026-12-02 11:37:46 UTC  CROP  P28 P28_c01.jpg scan_box=1164,2809,1393,2904 size=700x290
2026-12-02 11:37:46 UTC  CROP  P28 P28_c02.jpg scan_box=1455,2816,1750,2906 size=700x214
2026-12-02 11:38:51 UTC  READINGS  places=16 letters=30 seen_sha256=dd26b48842feaaa765a1961061c3228bdfb03d5a4541a1d5b082bd687a9bff67
2026-12-02 11:41:53 UTC  APPLY  places=16 changed=4 page_sha256=6f27845ac7f796f5ea35e8b3a1b8090ace02a94c5e64158cdfcef43bbc16fad8 answers_sha256=850179cf2ac0cedf994d0c3d9f6af47252560d0a85317f8cb45f148da6c2ea57 unknown_commands=0
2026-12-02 11:41:53 UTC  DONE  all conditions hold
2026-12-02 11:44:49 UTC  APPLY  places=16 changed=4 page_sha256=6f27845ac7f796f5ea35e8b3a1b8090ace02a94c5e64158cdfcef43bbc16fad8 answers_sha256=88c89dae6ff8653075bc02864a76403396af6d9c0eee1577bc16d552c7ea2002 unknown_commands=0
2026-12-02 11:44:49 UTC  DONE  all conditions hold
2026-12-02 12:14:13 UTC  DONE  all conditions hold
```
