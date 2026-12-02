# How the run worked: Q134x2_26_134-2_111

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_26_134-2_111

Page: cote 134-2, scan 111. Written by tools/done.py from out/progress.log, 2026-12-02 14:18:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| low | 3 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:17:41 UTC  PLACES  places=9 pictures=7 his=0 placed_by_map=53
2026-12-02 13:18:58 UTC  CROP  P01 P01_c01.jpg scan_box=938,251,986,305 size=622x700
2026-12-02 13:18:59 UTC  CROP  P03 P03_c01.jpg scan_box=502,295,621,362 size=700x394
2026-12-02 13:18:59 UTC  CROP  P03 P03_c02.jpg scan_box=674,293,800,363 size=700x389
2026-12-02 13:18:59 UTC  CROP  P09 P09_c01.jpg scan_box=493,506,827,566 size=700x126
2026-12-02 13:19:00 UTC  CROP  P16 P16_c01.jpg scan_box=903,676,1015,734 size=700x362
2026-12-02 13:19:00 UTC  CROP  P16 P16_c02.jpg scan_box=1013,664,1186,732 size=700x275
2026-12-02 13:19:01 UTC  CROP  P20 P20_c01.jpg scan_box=664,778,842,838 size=700x236
2026-12-02 13:19:01 UTC  CROP  P22 P22_c01.jpg scan_box=743,824,808,892 size=669x700
2026-12-02 13:19:01 UTC  CROP  P40 P40_c01.jpg scan_box=182,1678,262,1725 size=700x411
2026-12-02 13:19:02 UTC  CROP  P45 P45_c01.jpg scan_box=1291,1746,1363,1787 size=700x399
2026-12-02 13:19:02 UTC  CROP  P46 P46_c01.jpg scan_box=184,1785,323,1834 size=700x247
2026-12-02 13:19:03 UTC  CROP  X01 X01_c01.jpg scan_box=1380,671,1545,727 size=700x238 on=G02
2026-12-02 13:20:12 UTC  READINGS  places=9 letters=9 seen_sha256=c1fa239fa8348144d7f1ef200719cbb1bef034e2504520e77d35fe5ce069c877
2026-12-02 13:21:48 UTC  CROP  X02 X02_c01.jpg scan_box=1461,1407,1644,1472 size=700x249 on=G05
2026-12-02 13:22:44 UTC  APPLY  places=9 changed=5 page_sha256=f9102a15c4524c50472d81eb063c451c9a42a81697ad61ec1b4760a94995db92 answers_sha256=5e294475545676bc971d156accabfa4f8b16618e832481bf2925182d32883290 unknown_commands=0
2026-12-02 13:22:44 UTC  DONE  all conditions hold
2026-12-02 14:18:53 UTC  DONE  all conditions hold
```
