# How the run worked: Q157x4_30_157-4_151

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_30_157-4_151

Page: cote 157-4, scan 151. Written by tools/done.py from out/progress.log, 2026-12-03 16:06:56 UTC.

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
| INK | 3 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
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
2026-12-03 15:46:56 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=32
2026-12-03 15:47:43 UTC  CROP  P01 P01_c01.jpg scan_box=509,115,777,197 size=700x214
2026-12-03 15:47:43 UTC  CROP  P01 P01_c02.jpg scan_box=1001,178,1097,244 size=700x481
2026-12-03 15:47:44 UTC  CROP  P01 P01_c03.jpg scan_box=410,228,1164,309 size=700x75
2026-12-03 15:47:44 UTC  CROP  P03 P03_c01.jpg scan_box=539,369,798,455 size=700x232
2026-12-03 15:47:44 UTC  CROP  P07 P07_c01.jpg scan_box=1052,591,1217,665 size=700x314
2026-12-03 15:47:44 UTC  CROP  P09 P09_c01.jpg scan_box=695,848,820,980 size=663x700
2026-12-03 15:47:45 UTC  CROP  P11 P11_c01.jpg scan_box=886,1014,1327,1100 size=700x137
2026-12-03 15:47:45 UTC  CROP  P20 P20_c01.jpg scan_box=682,1537,1109,1652 size=700x189
2026-12-03 15:47:45 UTC  CROP  P24 P24_c01.jpg scan_box=945,1803,1068,1874 size=700x404
2026-12-03 15:47:45 UTC  CROP  P26 P26_c01.jpg scan_box=620,1951,878,2019 size=700x184
2026-12-03 15:49:01 UTC  CROP  P01 P01_c04.jpg scan_box=722,224,1171,296 size=700x112
2026-12-03 15:49:20 UTC  READINGS  places=8 letters=8 seen_sha256=2d84a8bb9aa7496146f306dbb25a7bc689898b70de705b9d5e3547c84a50b709
2026-12-03 15:51:01 UTC  APPLY  places=8 changed=4 page_sha256=d3317e32c7731ce6a6dfaa79fc893138db2777bd01247b8b0b9162571c93b360 answers_sha256=39d0b480ff8df91b9df19faa9677ec786a67b13fcecfe0efc8ae6594ee7d72fa unknown_commands=1
2026-12-03 15:51:01 UTC  DONE  all conditions hold
2026-12-03 15:52:03 UTC  APPLY  places=8 changed=4 page_sha256=52a72e5ddbe59e934481254096712b4ad3bf550becfdbfc71e9784d8e32830af answers_sha256=1a2c6c1e7521fd44f4ca4832aad2aaabf4be712b001d57b6ad7702c55cab62e5 unknown_commands=0
2026-12-03 15:52:03 UTC  DONE  all conditions hold
2026-12-03 16:06:56 UTC  DONE  all conditions hold
```
