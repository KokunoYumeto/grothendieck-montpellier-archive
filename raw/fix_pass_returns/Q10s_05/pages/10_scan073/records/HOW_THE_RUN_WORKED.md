# How the run worked: Q10s_05_10_073

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q10s_05_10_073

Page: cote 10, scan 73. Written by tools/done.py from out/progress.log, 2026-12-02 16:23:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 4 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 16:01:06 UTC  PLACES  places=12 pictures=6 his=0 placed_by_map=32
2026-12-02 16:02:20 UTC  CROP  P03 P03_c01.jpg scan_box=588,257,837,498 size=700x678
2026-12-02 16:02:20 UTC  CROP  P03 P03_c02.jpg scan_box=818,256,1106,495 size=700x581
2026-12-02 16:02:20 UTC  CROP  P05 P05_c01.jpg scan_box=277,556,471,612 size=700x202
2026-12-02 16:02:21 UTC  CROP  P06 P06_c01.jpg scan_box=507,554,711,611 size=700x196
2026-12-02 16:02:21 UTC  CROP  P11 P11_c01.jpg scan_box=582,784,739,842 size=700x259
2026-12-02 16:02:21 UTC  CROP  P17 P17_c01.jpg scan_box=274,1088,362,1136 size=700x382
2026-12-02 16:02:21 UTC  CROP  P20 P20_c01.jpg scan_box=561,1153,892,1215 size=700x131
2026-12-02 16:02:21 UTC  CROP  P21 P21_c01.jpg scan_box=723,1206,844,1303 size=700x561
2026-12-02 16:02:22 UTC  CROP  P21 P21_c02.jpg scan_box=1010,1220,1229,1307 size=700x278
2026-12-02 16:02:22 UTC  CROP  P24 P24_c01.jpg scan_box=439,1594,519,1652 size=700x508
2026-12-02 16:02:22 UTC  CROP  P27 P27_c01.jpg scan_box=1134,1814,1206,1865 size=700x496
2026-12-02 16:02:22 UTC  CROP  P28 P28_c01.jpg scan_box=273,1871,381,1946 size=700x486
2026-12-02 16:02:22 UTC  CROP  P29 P29_c01.jpg scan_box=583,1864,704,1943 size=700x457
2026-12-02 16:02:22 UTC  CROP  P30 P30_c01.jpg scan_box=1145,1878,1308,1950 size=700x309
2026-12-02 16:03:34 UTC  READINGS  places=12 letters=13 seen_sha256=d4e4cdc98ebdf0ae6e303764267780ffeed93b79b8e45e259cd31f5fcf6e664c
2026-12-02 16:23:13 UTC  APPLY  places=12 changed=9 page_sha256=280677cecc0610b413496d788c5e198ff59f1ad58eae7eb23c5f2bf70b13d2b2 answers_sha256=c47e4a99851befc778fbefa49528ce996931749f79dc41ca3926f38814678c4a unknown_commands=0
2026-12-02 16:23:13 UTC  DONE  all conditions hold
2026-12-02 16:23:32 UTC  DONE  all conditions hold
```
