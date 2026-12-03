# How the run worked: Q157x5_24_157-5_121

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_24_157-5_121

Page: cote 157-5, scan 121. Written by tools/done.py from out/progress.log, 2026-12-03 18:49:04 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:30:38 UTC  PLACES  places=8 pictures=3 his=0 placed_by_map=13
2026-12-03 18:31:12 UTC  CROP  P01 P01_c01.jpg scan_box=822,72,924,126 size=700x371
2026-12-03 18:31:12 UTC  CROP  P01 P01_c02.jpg scan_box=762,410,896,482 size=700x376
2026-12-03 18:31:12 UTC  CROP  P01 P01_c03.jpg scan_box=963,237,1080,405 size=488x700
2026-12-03 18:31:12 UTC  CROP  P04 P04_c01.jpg scan_box=1061,925,1248,1029 size=700x389
2026-12-03 18:31:12 UTC  CROP  P06 P06_c01.jpg scan_box=285,1796,437,1914 size=700x543
2026-12-03 18:31:12 UTC  CROP  P07 P07_c01.jpg scan_box=1175,1741,1669,1857 size=700x164
2026-12-03 18:31:13 UTC  CROP  P08 P08_c01.jpg scan_box=275,2088,627,2182 size=700x187
2026-12-03 18:31:13 UTC  CROP  P10 P10_c01.jpg scan_box=261,2186,478,2286 size=700x323
2026-12-03 18:31:13 UTC  CROP  P11 P11_c01.jpg scan_box=924,2092,1091,2177 size=700x356
2026-12-03 18:31:13 UTC  CROP  P12 P12_c01.jpg scan_box=943,2177,1070,2270 size=700x513
2026-12-03 18:32:11 UTC  CROP  P07 P07_c02.jpg scan_box=1380,1739,1672,1836 size=700x233
2026-12-03 18:32:29 UTC  READINGS  places=8 letters=8 seen_sha256=8133ef5b2746c7124039d43cd225357b5d6a68f5e707f9d8dffbba2084de30a1
2026-12-03 18:34:17 UTC  APPLY  places=8 changed=6 page_sha256=e8fe893d4e8cdf80c81e5a1d77d2bf409851484365b08fc96ad7bf074b560ebb answers_sha256=ecd1c75de4e25d5f55fb977ac63a39c333fbae1590d36227e37572ad4a57f645 unknown_commands=0
2026-12-03 18:34:17 UTC  DONE  all conditions hold
2026-12-03 18:49:04 UTC  DONE  all conditions hold
```
