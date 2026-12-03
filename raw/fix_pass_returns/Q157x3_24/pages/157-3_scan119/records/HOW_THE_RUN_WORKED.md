# How the run worked: Q157x3_24_157-3_119

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_24_157-3_119

Page: cote 157-3, scan 119. Written by tools/done.py from out/progress.log, 2026-12-03 17:09:04 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:05:09 UTC  PLACES  places=5 pictures=5 his=0 placed_by_map=17
2026-12-03 17:05:54 UTC  CROP  P01 P01_c01.jpg scan_box=417,89,658,175 size=700x250
2026-12-03 17:05:54 UTC  CROP  P02 P02_c01.jpg scan_box=890,273,1211,402 size=700x281
2026-12-03 17:05:54 UTC  CROP  P02 P02_c02.jpg scan_box=1210,268,1651,338 size=700x111
2026-12-03 17:05:55 UTC  CROP  P03 P03_c01.jpg scan_box=600,475,910,589 size=700x257
2026-12-03 17:05:55 UTC  CROP  P03 P03_c02.jpg scan_box=924,553,1479,677 size=700x156
2026-12-03 17:05:55 UTC  CROP  P12 P12_c01.jpg scan_box=982,1664,1246,1861 size=700x522
2026-12-03 17:05:56 UTC  CROP  P12 P12_c02.jpg scan_box=1237,1664,1582,1880 size=700x438
2026-12-03 17:05:56 UTC  CROP  P16 P16_c01.jpg scan_box=394,2186,522,2274 size=700x481
2026-12-03 17:05:57 UTC  CROP  X01 X01_c01.jpg scan_box=1049,1421,1272,1512 size=700x286 on=G03
2026-12-03 17:06:54 UTC  READINGS  places=5 letters=5 seen_sha256=060f314012497e407548b54b4bf256896004cb8f8b9c1d60988294ebffce7b95
2026-12-03 17:09:03 UTC  APPLY  places=5 changed=4 page_sha256=65570d0825dc2c9377155b9c0cef93f6ed49eb6e831a046186b3c5882b0008cb answers_sha256=ada1377f1022786d0b751f54d10958290a44f35e7bd3cb1dc5e60540d6f7bc41 unknown_commands=0
2026-12-03 17:09:04 UTC  DONE  all conditions hold
```
