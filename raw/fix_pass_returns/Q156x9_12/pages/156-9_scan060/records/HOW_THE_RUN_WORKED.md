# How the run worked: Q156x9_12_156-9_060

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_12_156-9_060

Page: cote 156-9, scan 60. Written by tools/done.py from out/progress.log, 2026-12-03 14:37:04 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 9 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 15 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:30:21 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=19
2026-12-03 14:31:38 UTC  CROP  P01 P01_c01.jpg scan_box=797,113,1001,199 size=700x295
2026-12-03 14:31:38 UTC  CROP  P02 P02_c01.jpg scan_box=636,184,803,294 size=700x461
2026-12-03 14:31:38 UTC  CROP  P02 P02_c02.jpg scan_box=798,172,1135,319 size=700x305
2026-12-03 14:31:38 UTC  CROP  P02 P02_c03.jpg scan_box=1182,205,1486,425 size=700x507
2026-12-03 14:31:39 UTC  CROP  P02 P02_c04.jpg scan_box=748,328,1185,462 size=700x215
2026-12-03 14:31:39 UTC  CROP  P03 P03_c01.jpg scan_box=483,489,1001,653 size=700x222
2026-12-03 14:31:39 UTC  CROP  P04 P04_c01.jpg scan_box=1095,500,1450,651 size=700x298
2026-12-03 14:31:39 UTC  CROP  P06 P06_c01.jpg scan_box=930,661,1274,754 size=700x189
2026-12-03 14:31:39 UTC  CROP  P09 P09_c01.jpg scan_box=364,877,507,968 size=700x445
2026-12-03 14:31:39 UTC  CROP  P10 P10_c01.jpg scan_box=589,873,759,964 size=700x375
2026-12-03 14:31:40 UTC  CROP  P11 P11_c01.jpg scan_box=619,957,746,1064 size=700x590
2026-12-03 14:31:40 UTC  CROP  P12 P12_c01.jpg scan_box=976,1103,1060,1199 size=612x700
2026-12-03 14:31:40 UTC  CROP  P13 P13_c01.jpg scan_box=1165,1103,1386,1223 size=700x380
2026-12-03 14:31:40 UTC  CROP  P14 P14_c01.jpg scan_box=1086,1206,1330,1313 size=700x307
2026-12-03 14:31:40 UTC  CROP  P15 P15_c01.jpg scan_box=299,1347,700,1479 size=700x230
2026-12-03 14:31:40 UTC  CROP  P16 P16_c01.jpg scan_box=788,1782,950,1949 size=679x700
2026-12-03 14:31:41 UTC  CROP  P17 P17_c01.jpg scan_box=472,2021,841,2111 size=700x171
2026-12-03 14:31:41 UTC  CROP  P18 P18_c01.jpg scan_box=878,2012,1185,2102 size=700x205
2026-12-03 14:31:41 UTC  CROP  P19 P19_c01.jpg scan_box=1286,2090,1564,2182 size=700x232
2026-12-03 14:31:41 UTC  CROP  P20 P20_c01.jpg scan_box=44,224,453,605 size=700x652
2026-12-03 14:33:25 UTC  READINGS  places=17 letters=31 seen_sha256=051c3d373391f0e18e61a9a4a7a64c9240e250f1ecd93e7268d61e882b8ced8a
2026-12-03 14:35:19 UTC  CROP  X01 X01_c01.jpg scan_box=493,671,842,766 size=700x191 on=G02
2026-12-03 14:35:19 UTC  CROP  P05 P05_c01.jpg scan_box=526,682,637,764 size=700x517 on=G02
2026-12-03 14:37:04 UTC  APPLY  places=17 changed=12 page_sha256=a5fb8a5194c88686f8e5838ff2e2e4b1a16dc4b359fbb8574515d04d1def8ed3 answers_sha256=2307e87886e6aa639a282726ce9f7d38b674b056096b952da6e4c4ca46de671e unknown_commands=0
2026-12-03 14:37:04 UTC  DONE  all conditions hold
```
