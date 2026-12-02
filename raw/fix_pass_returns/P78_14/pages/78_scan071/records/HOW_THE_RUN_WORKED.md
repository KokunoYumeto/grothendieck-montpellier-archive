# How the run worked: P78_14_78_071

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P78_14_78_071

Page: cote 78, scan 71. Written by tools/done.py from out/progress.log, 2026-12-02 08:32:51 UTC.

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
| a letter | 15 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 8 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 16 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 13 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-01 18:43:45 UTC  PLACES  places=19 pictures=4 his=0 placed_by_map=31
2026-12-02 07:58:47 UTC  CROP  P02 P02_c01.jpg scan_box=666,47,1092,164 size=700x192
2026-12-02 07:58:47 UTC  CROP  P03 P03_c01.jpg scan_box=1190,174,1512,246 size=700x157
2026-12-02 07:58:47 UTC  CROP  P05 P05_c01.jpg scan_box=1223,267,1460,344 size=700x227
2026-12-02 07:58:47 UTC  CROP  P08 P08_c01.jpg scan_box=1005,359,1325,451 size=700x201
2026-12-02 07:58:47 UTC  CROP  P09 P09_c01.jpg scan_box=895,443,1079,523 size=700x304
2026-12-02 07:58:47 UTC  CROP  P09 P09_c02.jpg scan_box=1039,438,1230,543 size=700x385
2026-12-02 07:58:47 UTC  CROP  P10 P10_c01.jpg scan_box=643,588,934,698 size=700x265
2026-12-02 07:58:48 UTC  CROP  P12 P12_c01.jpg scan_box=1106,578,1317,675 size=700x322
2026-12-02 07:58:48 UTC  CROP  P15 P15_c01.jpg scan_box=1397,657,1660,760 size=700x274
2026-12-02 07:58:48 UTC  CROP  P17 P17_c01.jpg scan_box=1360,763,1621,884 size=700x325
2026-12-02 07:58:48 UTC  CROP  P18 P18_c01.jpg scan_box=212,945,440,1033 size=700x270
2026-12-02 07:58:48 UTC  CROP  P19 P19_c01.jpg scan_box=1163,883,1376,987 size=700x342
2026-12-02 07:58:48 UTC  CROP  P22 P22_c01.jpg scan_box=979,1079,1081,1173 size=700x645
2026-12-02 07:58:48 UTC  CROP  P23 P23_c01.jpg scan_box=401,1217,636,1331 size=700x340
2026-12-02 07:58:49 UTC  CROP  P27 P27_c01.jpg scan_box=1230,1550,1464,1646 size=700x287
2026-12-02 07:58:49 UTC  CROP  P28 P28_c01.jpg scan_box=213,1719,413,1843 size=700x434
2026-12-02 07:58:49 UTC  CROP  P31 P31_c01.jpg scan_box=701,1917,955,2011 size=700x259
2026-12-02 07:58:49 UTC  CROP  P12 P12_c02.jpg scan_box=221,703,473,795 size=700x256 on=G02
2026-12-02 08:00:17 UTC  READINGS  places=19 letters=38 seen_sha256=5b93e3f3d7d2bdee9c0b17b1306acd8b8cc0afb8c03128c2fe0c0efdd5cc1fe1
2026-12-02 08:02:18 UTC  CROP  P28 P28_c02.jpg scan_box=226,1738,296,1811 size=671x700
2026-12-02 08:02:18 UTC  CROP  P28 P28_c03.jpg scan_box=463,599,532,664 size=700x659 on=G01
2026-12-02 08:02:18 UTC  CROP  P28 P28_c04.jpg scan_box=340,1738,413,1796 size=700x556
2026-12-02 08:04:04 UTC  APPLY  places=19 changed=3 page_sha256=47eae5ce1359521eb040fdad146e952e2a26f40277b58fc4f430cbfa8335fc7a answers_sha256=3effb0858b2e4d67aaa64739b6938b00d7067f5cdb72fa65ece71e1e666ff8e9 unknown_commands=0
2026-12-02 08:04:04 UTC  DONE  all conditions hold
2026-12-02 08:25:05 UTC  DONE  all conditions hold
2026-12-02 08:32:51 UTC  DONE  all conditions hold
```
