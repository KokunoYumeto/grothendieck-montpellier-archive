# How the run worked: Q29_14_29_085

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_14_29_085

Page: cote 29, scan 85. Written by tools/done.py from out/progress.log, 2026-12-03 16:01:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 1 place pictures, 1 `_his` pictures |
| step 2, cut with crop.py | 3 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

1 places listed.

| by choice | places |
|---|---|
| open | 1 |

| decided by | places |
|---|---|
| STROKE | 1 |

| confidence | places |
|---|---|
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:57:12 UTC  PLACES  places=1 pictures=1 his=1 placed_by_map=1
2026-12-03 15:58:29 UTC  CROP  P01 P01_c01.jpg scan_box=565,322,1085,460 size=700x186
2026-12-03 15:58:30 UTC  CROP  P01 P01_c02.jpg scan_box=781,619,887,698 size=700x522
2026-12-03 15:58:30 UTC  CROP  P01 P01_c03.jpg scan_box=656,1051,877,1139 size=700x279
2026-12-03 15:59:10 UTC  READINGS  places=1 letters=2 seen_sha256=b3edcf23539302d129d573caadf7d14548b9a077556a7fa35d484e3108d6010f
2026-12-03 16:01:11 UTC  APPLY  places=1 changed=1 page_sha256=9d1ad9bd6714f8d34af619b5eada0d9a4705ec418c46b4083ee2a38def9f17a6 answers_sha256=ea184b16c209bcb0f326627bc4b5054fe7148dd7bda465b1d08c7479bfedadf3 unknown_commands=0
2026-12-03 16:01:11 UTC  DONE  all conditions hold
```
