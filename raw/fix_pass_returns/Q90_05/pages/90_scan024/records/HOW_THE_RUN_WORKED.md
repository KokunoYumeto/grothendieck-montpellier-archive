# How the run worked: Q90_05_90_024

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q90_05_90_024

Page: cote 90, scan 24. Written by tools/done.py from out/progress.log, 2026-12-02 09:54:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 6 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 9 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 6 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:09:17 UTC  PLACES  places=18 pictures=4 his=0 placed_by_map=27
2026-12-02 09:11:32 UTC  CROP  P03 P03_c01.jpg scan_box=1042,75,1438,147 size=700x127
2026-12-02 09:11:32 UTC  CROP  P04 P04_c01.jpg scan_box=276,137,516,266 size=700x376
2026-12-02 09:11:32 UTC  CROP  P05 P05_c01.jpg scan_box=594,186,792,248 size=700x219
2026-12-02 09:11:32 UTC  CROP  P06 P06_c01.jpg scan_box=818,159,988,264 size=700x432
2026-12-02 09:11:33 UTC  CROP  P07 P07_c01.jpg scan_box=263,288,572,363 size=700x170
2026-12-02 09:11:33 UTC  CROP  P08 P08_c01.jpg scan_box=1105,373,1214,445 size=700x462
2026-12-02 09:11:33 UTC  CROP  P10 P10_c01.jpg scan_box=907,603,1182,671 size=700x173
2026-12-02 09:11:33 UTC  CROP  P11 P11_c01.jpg scan_box=295,685,675,772 size=700x160
2026-12-02 09:11:33 UTC  CROP  P13 P13_c01.jpg scan_box=580,773,738,853 size=700x354
2026-12-02 09:11:33 UTC  CROP  P14 P14_c01.jpg scan_box=957,840,1276,897 size=700x125
2026-12-02 09:11:34 UTC  CROP  P15 P15_c01.jpg scan_box=1127,874,1460,949 size=700x158
2026-12-02 09:11:34 UTC  CROP  P17 P17_c01.jpg scan_box=675,979,821,1088 size=700x523
2026-12-02 09:11:34 UTC  CROP  P19 P19_c01.jpg scan_box=296,1185,763,1297 size=700x168
2026-12-02 09:11:34 UTC  CROP  P20 P20_c01.jpg scan_box=1234,1606,1427,1694 size=700x319
2026-12-02 09:11:34 UTC  CROP  P23 P23_c01.jpg scan_box=771,1790,866,1877 size=700x641
2026-12-02 09:11:35 UTC  CROP  P24 P24_c01.jpg scan_box=608,1912,825,2009 size=700x313
2026-12-02 09:11:35 UTC  CROP  P28 P28_c01.jpg scan_box=24,1845,367,2118 size=700x557 on=G04
2026-12-02 09:19:40 UTC  CROP  P04 P04_c02.jpg scan_box=345,122,502,192 size=700x312
2026-12-02 09:21:26 UTC  READINGS  places=18 letters=33 seen_sha256=c667155b6ea313981e3b7bd273abe8eddaf7d1d194ac1cc1c6a86bcddc7d6732
2026-12-02 09:28:44 UTC  APPLY  places=18 changed=11 page_sha256=ba1428e9a6e5c36500c02cab0550c9981049da0f4aac0f0d57543dd3282557ec answers_sha256=9ede9f172b2dc5ff8d198665bf6807a3a759adc225f10107e0510c27861a738e unknown_commands=0
2026-12-02 09:28:45 UTC  DONE  all conditions hold
2026-12-02 09:54:51 UTC  DONE  all conditions hold
```
