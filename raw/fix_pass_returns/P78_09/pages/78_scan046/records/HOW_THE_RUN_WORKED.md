# How the run worked: P78_09_78_046

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P78_09_78_046

Page: cote 78, scan 46. Written by tools/done.py from out/progress.log, 2026-12-02 08:12:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 12 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 13 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:02:32 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=19
2026-12-02 08:03:47 UTC  CROP  P01 P01_c01.jpg scan_box=669,125,1142,228 size=700x152
2026-12-02 08:03:47 UTC  CROP  P02 P02_c01.jpg scan_box=798,219,1351,312 size=700x118
2026-12-02 08:03:47 UTC  CROP  P03 P03_c01.jpg scan_box=403,313,553,398 size=700x397
2026-12-02 08:03:47 UTC  CROP  P04 P04_c01.jpg scan_box=873,310,956,389 size=700x666
2026-12-02 08:03:47 UTC  CROP  P05 P05_c01.jpg scan_box=744,393,1300,481 size=700x111
2026-12-02 08:03:47 UTC  CROP  P06 P06_c01.jpg scan_box=341,566,546,684 size=700x403
2026-12-02 08:03:47 UTC  CROP  P07 P07_c01.jpg scan_box=1203,566,1575,682 size=700x218
2026-12-02 08:03:47 UTC  CROP  P10 P10_c01.jpg scan_box=784,960,1276,1070 size=700x157
2026-12-02 08:03:48 UTC  CROP  P10 P10_c02.jpg scan_box=1344,920,1574,1010 size=700x274
2026-12-02 08:03:48 UTC  CROP  P11 P11_c01.jpg scan_box=333,1072,421,1169 size=635x700
2026-12-02 08:03:48 UTC  CROP  P12 P12_c01.jpg scan_box=516,1082,610,1162 size=700x596
2026-12-02 08:03:48 UTC  CROP  P14 P14_c01.jpg scan_box=889,1518,1189,1601 size=700x194
2026-12-02 08:03:48 UTC  CROP  P15 P15_c01.jpg scan_box=1402,1755,1543,1844 size=700x442
2026-12-02 08:03:48 UTC  CROP  P17 P17_c01.jpg scan_box=789,1975,853,2043 size=659x700
2026-12-02 08:03:48 UTC  CROP  P18 P18_c01.jpg scan_box=985,1947,1063,2032 size=642x700
2026-12-02 08:03:49 UTC  CROP  P18 P18_c02.jpg scan_box=1173,1969,1298,2050 size=700x454
2026-12-02 08:03:49 UTC  CROP  P19 P19_c01.jpg scan_box=1417,2197,1641,2278 size=700x253
2026-12-02 08:04:50 UTC  CROP  P17 P17_c02.jpg scan_box=1076,668,1272,743 size=700x268 on=G02
2026-12-02 08:05:31 UTC  READINGS  places=15 letters=30 seen_sha256=b03b91efde8d8c5788698f2337c328fbce916b3436f857f14fa422fa9c7db579
2026-12-02 08:09:07 UTC  APPLY  places=15 changed=2 page_sha256=14506a7fb7cd984bcf400261bd9e0ccd6fc55f2c0a2403ff8b3b39e41bfe6527 answers_sha256=404ae5bff80aa4823ff59a96c3fd6713b347aa3c85148403f4f2409edf4b7591 unknown_commands=0
2026-12-02 08:09:07 UTC  DONE-NOT-YET  1 missing
2026-12-02 08:10:12 UTC  CROP  X01 X01_c01.jpg scan_box=963,767,1205,855 size=700x255 on=G02
2026-12-02 08:11:07 UTC  APPLY  places=15 changed=2 page_sha256=14506a7fb7cd984bcf400261bd9e0ccd6fc55f2c0a2403ff8b3b39e41bfe6527 answers_sha256=404ae5bff80aa4823ff59a96c3fd6713b347aa3c85148403f4f2409edf4b7591 unknown_commands=0
2026-12-02 08:11:07 UTC  DONE  all conditions hold
2026-12-02 08:12:24 UTC  DONE  all conditions hold
```
