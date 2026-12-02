# How the run worked: Q85_17_85_092

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q85_17_85_092

Page: cote 85, scan 92. Written by tools/done.py from out/progress.log, 2026-12-02 13:14:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:30:05 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=9
2026-12-02 12:31:24 UTC  CROP  P01 P01_c01.jpg scan_box=833,565,961,646 size=700x443
2026-12-02 12:31:25 UTC  CROP  P01 P01_c02.jpg scan_box=449,68,555,195 size=584x700
2026-12-02 12:31:25 UTC  CROP  P02 P02_c01.jpg scan_box=843,1125,966,1206 size=700x461
2026-12-02 12:31:25 UTC  CROP  P02 P02_c02.jpg scan_box=170,735,346,842 size=700x426
2026-12-02 12:31:25 UTC  CROP  P04 P04_c01.jpg scan_box=36,1408,460,1649 size=700x398 on=page.jpg
2026-12-02 12:31:25 UTC  CROP  P05 P05_c01.jpg scan_box=870,1568,1172,1639 size=700x165
2026-12-02 12:31:25 UTC  CROP  P06 P06_c01.jpg scan_box=1342,1782,1577,1853 size=700x211
2026-12-02 12:31:26 UTC  CROP  P07 P07_c01.jpg scan_box=231,1855,667,2040 size=700x297
2026-12-02 12:31:26 UTC  CROP  P08 P08_c01.jpg scan_box=935,1843,1030,1931 size=700x648
2026-12-02 12:31:26 UTC  CROP  P09 P09_c01.jpg scan_box=853,1954,1027,2049 size=700x382
2026-12-02 12:31:26 UTC  CROP  P09 P09_c02.jpg scan_box=1329,2087,1623,2163 size=700x181
2026-12-02 12:31:26 UTC  CROP  P09 P09_c03.jpg scan_box=1324,2229,1665,2347 size=700x242
2026-12-02 12:32:11 UTC  READINGS  places=8 letters=16 seen_sha256=f4b50ba1e020369e6671fc2a047dc2bfae85b53eb60e43f7788604c4fc2815ca
2026-12-02 12:35:25 UTC  APPLY  places=8 changed=4 page_sha256=ad2f505ee3de17b0ae146c083b4eff8a6598221099a8f24476e0728c9352258f answers_sha256=b5d8e0b8dee753917667d71bff55643bca4bfd9caa7ff6f0ce10bc95433b1dc8 unknown_commands=0
2026-12-02 12:35:25 UTC  DONE  all conditions hold
2026-12-02 13:09:36 UTC  APPLY  places=8 changed=4 page_sha256=ad2f505ee3de17b0ae146c083b4eff8a6598221099a8f24476e0728c9352258f answers_sha256=b5d8e0b8dee753917667d71bff55643bca4bfd9caa7ff6f0ce10bc95433b1dc8 unknown_commands=0
2026-12-02 13:09:36 UTC  DONE  all conditions hold
2026-12-02 13:14:54 UTC  DONE  all conditions hold
```
