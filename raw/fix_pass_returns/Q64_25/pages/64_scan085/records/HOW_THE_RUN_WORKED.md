# How the run worked: Q64_25_64_085

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_25_64_085

Page: cote 64, scan 85. Written by tools/done.py from out/progress.log, 2026-12-03 15:53:48 UTC.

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
| a letter | 6 |
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:48:39 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=17
2026-12-03 15:49:31 UTC  CROP  P03 P03_c01.jpg scan_box=274,442,551,545 size=700x260
2026-12-03 15:49:31 UTC  CROP  P04 P04_c01.jpg scan_box=841,531,1140,644 size=700x265
2026-12-03 15:49:31 UTC  CROP  P06 P06_c01.jpg scan_box=278,969,503,1044 size=700x233
2026-12-03 15:49:32 UTC  CROP  P07 P07_c01.jpg scan_box=973,900,1038,972 size=632x700
2026-12-03 15:49:32 UTC  CROP  P08 P08_c01.jpg scan_box=1349,905,1431,977 size=700x615
2026-12-03 15:49:32 UTC  CROP  P09 P09_c01.jpg scan_box=1298,1036,1399,1105 size=700x478
2026-12-03 15:49:33 UTC  CROP  P10 P10_c01.jpg scan_box=590,1178,880,1271 size=700x224
2026-12-03 15:49:33 UTC  CROP  P10 P10_c02.jpg scan_box=885,1153,1131,1271 size=700x336
2026-12-03 15:49:33 UTC  CROP  P11 P11_c01.jpg scan_box=735,1520,921,1631 size=700x418
2026-12-03 15:49:34 UTC  CROP  P11 P11_c02.jpg scan_box=242,1582,374,1648 size=700x350
2026-12-03 15:49:34 UTC  CROP  P16 P16_c01.jpg scan_box=412,2293,546,2347 size=700x282
2026-12-03 15:49:35 UTC  CROP  P17 P17_c01.jpg scan_box=983,2269,1213,2330 size=700x186
2026-12-03 15:50:22 UTC  READINGS  places=10 letters=19 seen_sha256=056d84ba140d293de6f74e19b8fe2c598d165d6ac6574a23059281884a2d077d
2026-12-03 15:51:51 UTC  APPLY  places=10 changed=4 page_sha256=0400f1c98eca34304f6e1705fb5db8a8c41a417c2ed04274f532e959cc9e3b0f answers_sha256=b3b573c5883d0d73d20dabd87bcc0f21ff8de9da566e579120c1cee72d18ad8c unknown_commands=0
2026-12-03 15:51:51 UTC  DONE  all conditions hold
2026-12-03 15:53:29 UTC  APPLY  places=10 changed=4 page_sha256=0400f1c98eca34304f6e1705fb5db8a8c41a417c2ed04274f532e959cc9e3b0f answers_sha256=bbe096a00844967943ffab7f02a32e5e951a350e3513fc63192ce7cda7b0382f unknown_commands=0
2026-12-03 15:53:29 UTC  DONE  all conditions hold
2026-12-03 15:53:48 UTC  DONE  all conditions hold
```
