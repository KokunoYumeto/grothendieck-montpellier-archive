# How the run worked: Q157x2_48_157-2_239

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_48_157-2_239

Page: cote 157-2, scan 239. Written by tools/done.py from out/progress.log, 2026-12-03 15:59:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:53:28 UTC  PLACES  places=7 pictures=5 his=0 placed_by_map=26
2026-12-03 15:54:22 UTC  CROP  P05 P05_c01.jpg scan_box=518,328,758,410 size=700x239
2026-12-03 15:54:22 UTC  CROP  P06 P06_c01.jpg scan_box=775,304,1051,396 size=700x233
2026-12-03 15:54:22 UTC  CROP  P07 P07_c01.jpg scan_box=1189,308,1342,376 size=700x311
2026-12-03 15:54:23 UTC  CROP  P12 P12_c01.jpg scan_box=771,783,954,865 size=700x314
2026-12-03 15:54:23 UTC  CROP  P17 P17_c01.jpg scan_box=240,1423,600,1528 size=700x204
2026-12-03 15:54:23 UTC  CROP  P26 P26_c01.jpg scan_box=937,2242,1267,2311 size=700x146
2026-12-03 15:54:23 UTC  CROP  P26 P26_c02.jpg scan_box=1268,2215,1630,2308 size=700x180
2026-12-03 15:54:23 UTC  CROP  P27 P27_c01.jpg scan_box=20,530,326,1123 size=361x700 on=G02
2026-12-03 15:55:39 UTC  CROP  P27 P27_c02.jpg scan_box=16,731,266,1062 size=529x700 on=G02
2026-12-03 15:56:32 UTC  READINGS  places=7 letters=7 seen_sha256=fe3028dd55f5cf96509d653a500d7077904020dacf34079a885da9d047124774
2026-12-03 15:58:20 UTC  CROP  X01 X01_c01.jpg scan_box=354,507,718,630 size=700x237 on=G01
2026-12-03 15:58:20 UTC  CROP  X02 X02_c01.jpg scan_box=213,656,618,776 size=700x207 on=G02
2026-12-03 15:59:56 UTC  APPLY  places=7 changed=6 page_sha256=489dc1ff5a454f822b363e5330e7cc0894cc6ec57f09c795f52b51a4812895c3 answers_sha256=c5b8ed771bea7038f48af4f728c1f43db837d0a3956ed447004a16f624ad1d30 unknown_commands=0
2026-12-03 15:59:57 UTC  DONE  all conditions hold
```
