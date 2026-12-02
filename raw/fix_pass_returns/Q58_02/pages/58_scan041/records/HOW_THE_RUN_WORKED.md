# How the run worked: Q58_02_58_041

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q58_02_58_041

Page: cote 58, scan 41. Written by tools/done.py from out/progress.log, 2026-12-02 12:52:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 6 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 10 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:40:23 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=19
2026-12-02 12:42:16 UTC  CROP  P01 P01_c01.jpg scan_box=318,29,974,165 size=700x145
2026-12-02 12:42:16 UTC  CROP  P02 P02_c01.jpg scan_box=1245,68,1654,182 size=700x195
2026-12-02 12:42:16 UTC  CROP  P03 P03_c01.jpg scan_box=842,146,1090,210 size=700x181
2026-12-02 12:42:16 UTC  CROP  P04 P04_c01.jpg scan_box=505,199,606,268 size=700x478
2026-12-02 12:42:16 UTC  CROP  P06 P06_c01.jpg scan_box=414,316,729,410 size=700x209
2026-12-02 12:42:17 UTC  CROP  P07 P07_c01.jpg scan_box=1168,313,1248,408 size=589x700
2026-12-02 12:42:17 UTC  CROP  P07 P07_c02.jpg scan_box=1247,337,1451,410 size=700x250
2026-12-02 12:42:17 UTC  CROP  P08 P08_c01.jpg scan_box=564,419,880,504 size=700x188
2026-12-02 12:42:17 UTC  CROP  P10 P10_c01.jpg scan_box=260,609,568,685 size=700x173
2026-12-02 12:42:17 UTC  CROP  P14 P14_c01.jpg scan_box=227,1222,319,1324 size=631x700
2026-12-02 12:42:18 UTC  CROP  P15 P15_c01.jpg scan_box=304,1222,558,1320 size=700x270
2026-12-02 12:42:18 UTC  CROP  P16 P16_c01.jpg scan_box=907,1473,1375,1710 size=700x354
2026-12-02 12:42:18 UTC  CROP  P16 P16_c02.jpg scan_box=349,1727,940,1827 size=700x118
2026-12-02 12:42:18 UTC  CROP  P17 P17_c01.jpg scan_box=336,1954,489,2053 size=700x453 on=G05
2026-12-02 12:42:18 UTC  CROP  P18 P18_c01.jpg scan_box=844,1947,1106,2037 size=700x240 on=G05
2026-12-02 12:42:19 UTC  CROP  P19 P19_c01.jpg scan_box=580,2036,733,2113 size=700x352
2026-12-02 12:45:14 UTC  READINGS  places=14 letters=27 seen_sha256=37e89add6ddf0d8f21019f5f9d18e964013630ce66bbaf99bdb1a4dd8010d151
2026-12-02 12:50:01 UTC  APPLY  places=14 changed=6 page_sha256=c119b4cc082df0bdac52daa50ad3c42c540e64021712f156b2eb4dd37514b95a answers_sha256=d765d4335eb6d22610007183cdd686d955d85e9ba02d37ebe75e18a605eda67c unknown_commands=2
2026-12-02 12:50:01 UTC  DONE  all conditions hold
2026-12-02 12:50:13 UTC  APPLY  places=14 changed=6 page_sha256=02f79dd10efb37d29d36e99d8b6c71721b75657733592219127a13615dd329d1 answers_sha256=7ab612505b97c77c238fca23a801c83995997b837e2b6f9e141a6102889a4814 unknown_commands=0
2026-12-02 12:50:13 UTC  DONE  all conditions hold
2026-12-02 12:52:16 UTC  DONE  all conditions hold
```
