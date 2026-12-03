# How the run worked: Q157x3_14_157-3_070

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_14_157-3_070

Page: cote 157-3, scan 70. Written by tools/done.py from out/progress.log, 2026-12-03 16:29:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 5 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:06:39 UTC  PLACES  places=4 pictures=5 his=0 placed_by_map=13
2026-12-03 16:07:08 UTC  CROP  P03 P03_c01.jpg scan_box=260,911,663,1017 size=700x184 on=G03
2026-12-03 16:07:09 UTC  CROP  P08 P08_c01.jpg scan_box=674,1164,981,1270 size=700x242
2026-12-03 16:07:09 UTC  CROP  P14 P14_c01.jpg scan_box=137,744,266,828 size=700x456
2026-12-03 16:07:09 UTC  CROP  P15 P15_c01.jpg scan_box=15,1103,379,1403 size=700x577 on=page.jpg
2026-12-03 16:07:09 UTC  CROP  P15 P15_c02.jpg scan_box=155,916,602,1191 size=700x431 on=page.jpg
2026-12-03 16:07:54 UTC  READINGS  places=4 letters=4 seen_sha256=6d0320287ec0065b28b1a606c3cdf3c039d2feac27aa8969cea66cc60c6c67ca
2026-12-03 16:08:42 UTC  CROP  P15 P15_c03.jpg scan_box=116,1145,304,1286 size=700x525
2026-12-03 16:09:26 UTC  APPLY  places=4 changed=3 page_sha256=37fbcf9aceda5bb1db554910573e19156e3429ddc4ca90184092fe89fe6f03f3 answers_sha256=8eebddc54571c5c295208e91c1229acf280127c41a7458c06f0aa8f4900090d9 unknown_commands=0
2026-12-03 16:09:27 UTC  DONE  all conditions hold
2026-12-03 16:19:26 UTC  APPLY  places=4 changed=3 page_sha256=37fbcf9aceda5bb1db554910573e19156e3429ddc4ca90184092fe89fe6f03f3 answers_sha256=e2f6df7c9c18ee143c21633c1fc984856e02a7a986a9b58e7ca83294b5697cb6 unknown_commands=0
2026-12-03 16:19:26 UTC  DONE  all conditions hold
2026-12-03 16:29:00 UTC  DONE  all conditions hold
```
