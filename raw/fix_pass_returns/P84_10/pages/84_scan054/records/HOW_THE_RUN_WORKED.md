# How the run worked: P84_10_84_054

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P84_10_84_054

Page: cote 84, scan 54. Written by tools/done.py from out/progress.log, 2026-12-02 08:35:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 3 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| PLAIN | 1 |
| SKELETON | 4 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 3 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:05:34 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=20
2026-12-02 08:07:15 UTC  CROP  P01 P01_c01.jpg scan_box=397,24,773,110 size=700x160
2026-12-02 08:07:16 UTC  CROP  P02 P02_c01.jpg scan_box=781,15,1035,114 size=700x273
2026-12-02 08:07:16 UTC  CROP  P03 P03_c01.jpg scan_box=1065,107,1240,194 size=700x348
2026-12-02 08:07:16 UTC  CROP  P04 P04_c01.jpg scan_box=707,204,885,307 size=700x405
2026-12-02 08:07:16 UTC  CROP  P06 P06_c01.jpg scan_box=637,376,1142,483 size=700x148
2026-12-02 08:07:16 UTC  CROP  P09 P09_c01.jpg scan_box=650,882,1113,1004 size=700x184
2026-12-02 08:07:16 UTC  CROP  P09 P09_c02.jpg scan_box=518,1002,858,1084 size=700x169
2026-12-02 08:07:16 UTC  CROP  P10 P10_c01.jpg scan_box=473,1077,1136,1207 size=700x137
2026-12-02 08:07:17 UTC  CROP  P15 P15_c01.jpg scan_box=560,1589,1066,1694 size=700x145
2026-12-02 08:07:17 UTC  CROP  P16 P16_c01.jpg scan_box=559,1635,1134,1876 size=700x293
2026-12-02 08:07:17 UTC  CROP  P16 P16_c02.jpg scan_box=1179,1607,1638,1789 size=700x278
2026-12-02 08:07:17 UTC  CROP  P16 P16_c03.jpg scan_box=490,1795,947,2044 size=700x381
2026-12-02 08:07:17 UTC  CROP  P16 P16_c04.jpg scan_box=1155,1778,1672,2084 size=700x414
2026-12-02 08:07:17 UTC  CROP  P17 P17_c01.jpg scan_box=1280,2079,1417,2137 size=700x296
2026-12-02 08:07:17 UTC  CROP  P20 P20_c01.jpg scan_box=455,2241,1013,2333 size=700x115
2026-12-02 08:08:54 UTC  READINGS  places=13 letters=25 seen_sha256=6c44f0184123f2aa89fbb5ebb97bf0ba55efe91efd07da8b4ccc48324433b716
2026-12-02 08:10:17 UTC  CROP  P10 P10_c02.jpg scan_box=1025,1065,1143,1146 size=700x481
2026-12-02 08:12:06 UTC  APPLY  places=13 changed=8 page_sha256=8b9b48ac2fa35e7646f2eb45a3259bf04b40dee1389debb8a5da8999fcbc3e50 answers_sha256=a43ce49e14b7c0b1fcf0502647c48bc9006aa37b67cfe8f89fc4db5514f1a4e0 unknown_commands=0
2026-12-02 08:12:06 UTC  DONE  all conditions hold
2026-12-02 08:14:02 UTC  APPLY  places=13 changed=8 page_sha256=65233ecf96942434537edbe6ccad95a6a86b788c23c0a7ba4038f36dce2e41ed answers_sha256=7c8c8411b8c3b80cc9376993b97357274eedb06f529d9cfab38514af3d19389c unknown_commands=0
2026-12-02 08:14:02 UTC  DONE  all conditions hold
2026-12-02 08:35:11 UTC  DONE  all conditions hold
```
