# How the run worked: Q134x2_24_134-2_104

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_24_134-2_104

Page: cote 134-2, scan 104. Written by tools/done.py from out/progress.log, 2026-12-02 09:40:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:16:03 UTC  PLACES  places=12 pictures=8 his=0 placed_by_map=38
2026-12-02 09:17:21 UTC  CROP  P02 P02_c01.jpg scan_box=1060,213,1162,276 size=700x432
2026-12-02 09:17:21 UTC  CROP  P04 P04_c01.jpg scan_box=1367,354,1671,435 size=700x187 on=page.jpg
2026-12-02 09:17:21 UTC  CROP  P07 P07_c01.jpg scan_box=481,579,577,642 size=700x459
2026-12-02 09:17:22 UTC  CROP  P09 P09_c01.jpg scan_box=750,635,874,695 size=700x339
2026-12-02 09:17:22 UTC  CROP  P14 P14_c01.jpg scan_box=344,899,421,973 size=700x673
2026-12-02 09:17:22 UTC  CROP  P16 P16_c01.jpg scan_box=1002,900,1094,965 size=700x495
2026-12-02 09:17:22 UTC  CROP  P17 P17_c01.jpg scan_box=536,1045,606,1114 size=700x690
2026-12-02 09:17:22 UTC  CROP  P18 P18_c01.jpg scan_box=604,1061,662,1116 size=700x664
2026-12-02 09:17:22 UTC  CROP  P19 P19_c01.jpg scan_box=808,1047,920,1118 size=700x444
2026-12-02 09:17:22 UTC  CROP  P23 P23_c01.jpg scan_box=708,1289,1065,1376 size=700x171
2026-12-02 09:17:23 UTC  CROP  P38 P38_c01.jpg scan_box=570,2221,738,2305 size=700x350 on=page.jpg
2026-12-02 09:17:23 UTC  CROP  P38 P38_c02.jpg scan_box=757,2229,1005,2297 size=700x192 on=page.jpg
2026-12-02 09:17:23 UTC  CROP  P39 P39_c01.jpg scan_box=0,1273,331,1577 size=700x643 on=G05
2026-12-02 09:18:41 UTC  READINGS  places=12 letters=12 seen_sha256=16b183460813659ca63e054b5f6d10856d51d1aa9be822625d0bdb70bb737f3e
2026-12-02 09:20:19 UTC  CROP  P39 P39_c02.jpg scan_box=87,1343,341,1497 size=700x424 on=G05
2026-12-02 09:21:30 UTC  APPLY  places=12 changed=10 page_sha256=8aed4512be0420b10897f8a59b9eba1ca77c4c7a42770c26040cb165bd70fc84 answers_sha256=4c6a19a38732c51f588d29f219d35dea46cefacbae4e421b8930aab5ddd690f2 unknown_commands=0
2026-12-02 09:21:30 UTC  DONE  all conditions hold
2026-12-02 09:34:26 UTC  READINGS  places=12 letters=12 seen_sha256=69095fc260389756ba5aee30a019ed41fcb4a2854b502f8aa779bb41e6372a42
2026-12-02 09:34:26 UTC  APPLY  places=12 changed=10 page_sha256=8aed4512be0420b10897f8a59b9eba1ca77c4c7a42770c26040cb165bd70fc84 answers_sha256=4c6a19a38732c51f588d29f219d35dea46cefacbae4e421b8930aab5ddd690f2 unknown_commands=0
2026-12-02 09:34:26 UTC  DONE  all conditions hold
2026-12-02 09:40:49 UTC  DONE  all conditions hold
```
