# How the run worked: Q157x2_58_157-2_288

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_58_157-2_288

Page: cote 157-2, scan 288. Written by tools/done.py from out/progress.log, 2026-12-03 17:04:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 3 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:58:13 UTC  PLACES  places=10 pictures=6 his=0 placed_by_map=19
2026-12-03 16:59:09 UTC  CROP  P01 P01_c01.jpg scan_box=697,121,776,183 size=700x549
2026-12-03 16:59:09 UTC  CROP  P02 P02_c01.jpg scan_box=685,180,1013,243 size=700x134
2026-12-03 16:59:10 UTC  CROP  P02 P02_c02.jpg scan_box=1060,182,1381,242 size=700x131
2026-12-03 16:59:10 UTC  CROP  P04 P04_c01.jpg scan_box=900,444,1027,506 size=700x342
2026-12-03 16:59:10 UTC  CROP  P05 P05_c01.jpg scan_box=626,574,791,623 size=700x208
2026-12-03 16:59:10 UTC  CROP  P05 P05_c02.jpg scan_box=1143,536,1492,659 size=700x247
2026-12-03 16:59:10 UTC  CROP  P09 P09_c01.jpg scan_box=686,1218,760,1309 size=569x700
2026-12-03 16:59:10 UTC  CROP  P12 P12_c01.jpg scan_box=311,1601,405,1656 size=700x410
2026-12-03 16:59:11 UTC  CROP  P13 P13_c01.jpg scan_box=685,1655,1095,1850 size=700x333
2026-12-03 16:59:11 UTC  CROP  P16 P16_c01.jpg scan_box=1448,2181,1572,2249 size=700x384
2026-12-03 16:59:11 UTC  CROP  P19 P19_c01.jpg scan_box=328,2304,753,2349 size=700x74
2026-12-03 17:00:39 UTC  CROP  P20 P20_c01.jpg scan_box=140,1996,346,2201 size=700x697 on=G05
2026-12-03 17:01:37 UTC  READINGS  places=10 letters=10 seen_sha256=8a971e50992c90a757aa47380cf823308228da2c38229075ba9d3be465c73250
2026-12-03 17:04:51 UTC  APPLY  places=10 changed=5 page_sha256=a5a9a9bea81ea86f56a5b956093669f56792ef65db00177acf82e01bee2f3940 answers_sha256=4471b0a32ff2b5ddb17d31cbf2804505bca44d351c41e610a16ad1d8d0741373 unknown_commands=0
2026-12-03 17:04:51 UTC  DONE  all conditions hold
```
