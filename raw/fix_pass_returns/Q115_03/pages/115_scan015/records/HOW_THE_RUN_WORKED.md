# How the run worked: Q115_03_115_015

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q115_03_115_015

Page: cote 115, scan 15. Written by tools/done.py from out/progress.log, 2026-12-02 12:58:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 8 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:31:45 UTC  PLACES  places=12 pictures=3 his=0 placed_by_map=12
2026-12-02 12:34:48 UTC  CROP  P01 P01_c01.jpg scan_box=631,87,950,208 size=700x266
2026-12-02 12:34:48 UTC  CROP  P01 P01_c02.jpg scan_box=1281,85,1471,211 size=700x464
2026-12-02 12:34:48 UTC  CROP  P02 P02_c01.jpg scan_box=356,105,470,257 size=525x700
2026-12-02 12:34:48 UTC  CROP  P03 P03_c01.jpg scan_box=378,269,481,359 size=700x612
2026-12-02 12:34:48 UTC  CROP  P04 P04_c01.jpg scan_box=442,384,910,514 size=700x194
2026-12-02 12:34:48 UTC  CROP  P04 P04_c02.jpg scan_box=533,568,761,707 size=700x427
2026-12-02 12:34:49 UTC  CROP  P05 P05_c01.jpg scan_box=214,879,691,994 size=700x169
2026-12-02 12:34:49 UTC  CROP  P06 P06_c01.jpg scan_box=181,1082,277,1211 size=521x700
2026-12-02 12:34:49 UTC  CROP  P06 P06_c02.jpg scan_box=595,1043,780,1188 size=700x549
2026-12-02 12:34:49 UTC  CROP  P06 P06_c03.jpg scan_box=875,1032,1225,1159 size=700x254
2026-12-02 12:34:49 UTC  CROP  P07 P07_c01.jpg scan_box=630,1463,939,1600 size=700x310
2026-12-02 12:34:49 UTC  CROP  P07 P07_c02.jpg scan_box=347,1931,702,2039 size=700x213 on=G03
2026-12-02 12:34:50 UTC  CROP  P08 P08_c01.jpg scan_box=1543,1448,1813,1585 size=700x355
2026-12-02 12:34:50 UTC  CROP  P09 P09_c01.jpg scan_box=1943,1426,2275,1567 size=700x297
2026-12-02 12:34:50 UTC  CROP  P10 P10_c01.jpg scan_box=2463,1434,2654,1546 size=700x410
2026-12-02 12:34:50 UTC  CROP  P11 P11_c01.jpg scan_box=1933,1579,2182,1730 size=700x424
2026-12-02 12:34:50 UTC  CROP  P12 P12_c01.jpg scan_box=1429,1780,1685,1908 size=700x350
2026-12-02 12:34:51 UTC  CROP  P12 P12_c02.jpg scan_box=1968,1759,2304,1910 size=700x315 on=G02
2026-12-02 12:39:46 UTC  READINGS  places=12 letters=24 seen_sha256=2e788ba7e5a8e66443f6039f394e3813abf01641230c0777789cd0bb4d694b17
2026-12-02 12:44:02 UTC  CROP  P11 P11_c02.jpg scan_box=1848,1624,1950,1724 size=700x686
2026-12-02 12:54:39 UTC  APPLY  places=12 changed=8 page_sha256=e334db472fd79af531a1fa48173b38fdfd955b5cbacb4febb7a6d81263fb54d2 answers_sha256=96b8161e37e2ce6f7cd82f0c492342b5624bb8f66585bcf8471cc803c0c8ffec unknown_commands=0
2026-12-02 12:54:39 UTC  DONE-NOT-YET  1 missing
2026-12-02 12:55:31 UTC  CROP  X01 X01_c01.jpg scan_box=235,1084,488,1362 size=637x700 on=G02
2026-12-02 12:56:59 UTC  APPLY  places=12 changed=8 page_sha256=e334db472fd79af531a1fa48173b38fdfd955b5cbacb4febb7a6d81263fb54d2 answers_sha256=11c9bccbecdbb8543897effbbfeb19c4237ca7fc77bdef410794b737812f5c90 unknown_commands=0
2026-12-02 12:56:59 UTC  DONE  all conditions hold
2026-12-02 12:58:10 UTC  DONE  all conditions hold
```
