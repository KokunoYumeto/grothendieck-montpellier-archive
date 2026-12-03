# How the run worked: Q157x4_67_157-4_337

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_67_157-4_337

Page: cote 157-4, scan 337. Written by tools/done.py from out/progress.log, 2026-12-03 15:57:29 UTC.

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
| mine | 7 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:41:20 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=18
2026-12-03 15:42:02 UTC  CROP  P02 P02_c01.jpg scan_box=1497,204,1595,289 size=700x607
2026-12-03 15:42:02 UTC  CROP  P05 P05_c01.jpg scan_box=369,597,478,681 size=700x539
2026-12-03 15:42:03 UTC  CROP  P06 P06_c01.jpg scan_box=606,665,749,769 size=700x509
2026-12-03 15:42:03 UTC  CROP  P10 P10_c01.jpg scan_box=832,1115,969,1194 size=700x404
2026-12-03 15:42:03 UTC  CROP  P11 P11_c01.jpg scan_box=752,1237,1149,1319 size=700x145
2026-12-03 15:42:04 UTC  CROP  P14 P14_c01.jpg scan_box=954,1609,1213,1692 size=700x224
2026-12-03 15:42:04 UTC  CROP  P15 P15_c01.jpg scan_box=729,2019,979,2098 size=700x221
2026-12-03 15:42:04 UTC  CROP  P15 P15_c02.jpg scan_box=687,2152,989,2219 size=700x155
2026-12-03 15:42:04 UTC  CROP  P16 P16_c01.jpg scan_box=423,2204,536,2313 size=700x675
2026-12-03 15:42:05 UTC  CROP  P17 P17_c01.jpg scan_box=1254,2078,1663,2266 size=700x322
2026-12-03 15:42:05 UTC  CROP  P18 P18_c01.jpg scan_box=1563,2185,1663,2284 size=700x693
2026-12-03 15:43:59 UTC  CROP  P07 P07_c01.jpg scan_box=1023,708,1167,780 size=700x350 on=G02
2026-12-03 15:44:28 UTC  READINGS  places=10 letters=10 seen_sha256=bd459d8537371fffdb4e26ae319e20ecc6e0ac5b3bf52479fbc5bd46a78af0c4
2026-12-03 15:46:42 UTC  APPLY  places=10 changed=8 page_sha256=78a011481b12e8e9d2105d2fd925567c9e56742fbde06bd875a360ea73ae3e1f answers_sha256=023e17aba0dd40f977aea4d0fd5037c868c479a71bbc3febfcacea8640c7fcef unknown_commands=0
2026-12-03 15:46:43 UTC  DONE  all conditions hold
2026-12-03 15:57:29 UTC  DONE  all conditions hold
```
