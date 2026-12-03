# How the run worked: Q157x3_20_157-3_097

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_20_157-3_097

Page: cote 157-3, scan 97. Written by tools/done.py from out/progress.log, 2026-12-03 15:29:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 9 |
| open | 1 |

| decided by | places |
|---|---|
| SENSE | 5 |
| SKELETON | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:24:17 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=14
2026-12-03 15:25:25 UTC  CROP  P01 P01_c01.jpg scan_box=670,98,873,166 size=700x234
2026-12-03 15:25:25 UTC  CROP  P02 P02_c01.jpg scan_box=579,250,786,347 size=700x328
2026-12-03 15:25:26 UTC  CROP  P03 P03_c01.jpg scan_box=640,549,895,627 size=700x214
2026-12-03 15:25:26 UTC  CROP  P05 P05_c01.jpg scan_box=1234,689,1368,767 size=700x407
2026-12-03 15:25:26 UTC  CROP  P07 P07_c01.jpg scan_box=724,889,1061,988 size=700x206
2026-12-03 15:25:26 UTC  CROP  P07 P07_c02.jpg scan_box=731,982,1079,1087 size=700x211
2026-12-03 15:25:27 UTC  CROP  P08 P08_c01.jpg scan_box=1425,1084,1571,1149 size=700x312
2026-12-03 15:25:27 UTC  CROP  P09 P09_c01.jpg scan_box=683,1251,747,1319 size=659x700
2026-12-03 15:25:27 UTC  CROP  P10 P10_c01.jpg scan_box=872,1231,946,1321 size=576x700
2026-12-03 15:25:28 UTC  CROP  P11 P11_c01.jpg scan_box=1154,1496,1366,1575 size=700x261
2026-12-03 15:25:28 UTC  CROP  P12 P12_c01.jpg scan_box=653,2014,1111,2155 size=700x216
2026-12-03 15:25:28 UTC  CROP  P12 P12_c02.jpg scan_box=978,1864,1114,1998 size=700x690
2026-12-03 15:26:44 UTC  READINGS  places=10 letters=10 seen_sha256=112017eac915061627d697058fee35e3db203d0de70524c80f2d4834f4efe542
2026-12-03 15:28:09 UTC  CROP  P02 P02_c02.jpg scan_box=1001,214,1096,308 size=700x693
2026-12-03 15:28:09 UTC  CROP  P12 P12_c03.jpg scan_box=659,2042,732,2154 size=456x700
2026-12-03 15:28:09 UTC  CROP  X01 X01_c01.jpg scan_box=989,1415,1115,1489 size=700x411 on=G04
2026-12-03 15:29:25 UTC  APPLY  places=10 changed=10 page_sha256=9156a35b81bc1a76edc6a4b5b45eab9f20f4f476e7089efaa28e152cecae43b3 answers_sha256=efd24fc0ffd02424530a31539462717cf63b65de6f39e52b4be69645bd9fb62f unknown_commands=0
2026-12-03 15:29:25 UTC  DONE  all conditions hold
```
