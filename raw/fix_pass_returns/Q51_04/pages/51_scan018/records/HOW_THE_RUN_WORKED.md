# How the run worked: Q51_04_51_018

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q51_04_51_018

Page: cote 51, scan 18. Written by tools/done.py from out/progress.log, 2026-12-02 12:02:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 3 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 6 |
| low | 6 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:26:58 UTC  PLACES  places=15 pictures=5 his=0 placed_by_map=23
2026-12-02 11:28:14 UTC  CROP  P03 P03_c01.jpg scan_box=778,78,1166,188 size=700x198
2026-12-02 11:28:14 UTC  CROP  P04 P04_c01.jpg scan_box=666,322,1086,392 size=700x117
2026-12-02 11:28:14 UTC  CROP  P05 P05_c01.jpg scan_box=344,374,812,436 size=700x93
2026-12-02 11:28:14 UTC  CROP  P06 P06_c01.jpg scan_box=729,400,832,494 size=700x639
2026-12-02 11:28:14 UTC  CROP  P11 P11_c01.jpg scan_box=1423,713,1671,792 size=700x223
2026-12-02 11:28:15 UTC  CROP  P13 P13_c01.jpg scan_box=425,988,883,1092 size=700x159
2026-12-02 11:28:15 UTC  CROP  P14 P14_c01.jpg scan_box=976,1268,1070,1327 size=700x439
2026-12-02 11:28:15 UTC  CROP  P15 P15_c01.jpg scan_box=1301,1255,1477,1338 size=700x330
2026-12-02 11:28:15 UTC  CROP  P16 P16_c01.jpg scan_box=1332,1348,1535,1428 size=700x276
2026-12-02 11:28:15 UTC  CROP  P18 P18_c01.jpg scan_box=1286,1558,1403,1630 size=700x431
2026-12-02 11:28:15 UTC  CROP  P19 P19_c01.jpg scan_box=468,1755,604,1858 size=700x530
2026-12-02 11:28:16 UTC  CROP  P20 P20_c01.jpg scan_box=849,1746,1225,1855 size=700x203
2026-12-02 11:28:16 UTC  CROP  P23 P23_c01.jpg scan_box=736,2122,857,2193 size=700x411
2026-12-02 11:28:16 UTC  CROP  P24 P24_c01.jpg scan_box=130,1098,229,1180 size=700x580 on=G03
2026-12-02 11:29:22 UTC  CROP  P08 P08_c01.jpg scan_box=840,608,1104,693 size=700x225
2026-12-02 11:29:56 UTC  READINGS  places=15 letters=30 seen_sha256=fea42f5e5518b79a0d1b5b62f404e394302a7ec582dc5f2c4489da21868b4510
2026-12-02 11:32:36 UTC  APPLY  places=15 changed=6 page_sha256=de8b9a5f3ea6bfae549016a736fa807d2a9684b223dd00a5d65d5c700bf6f54f answers_sha256=40b02493130dbff2704ef4ecbb9c47ded900565572cf4b1dd6f219aa1643ec8e unknown_commands=0
2026-12-02 11:32:36 UTC  DONE  all conditions hold
2026-12-02 12:01:17 UTC  APPLY  places=15 changed=6 page_sha256=de8b9a5f3ea6bfae549016a736fa807d2a9684b223dd00a5d65d5c700bf6f54f answers_sha256=40b02493130dbff2704ef4ecbb9c47ded900565572cf4b1dd6f219aa1643ec8e unknown_commands=0
2026-12-02 12:01:17 UTC  DONE  all conditions hold
2026-12-02 12:02:22 UTC  DONE  all conditions hold
```
