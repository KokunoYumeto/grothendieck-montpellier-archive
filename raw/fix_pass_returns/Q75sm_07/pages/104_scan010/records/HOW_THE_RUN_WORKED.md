# How the run worked: Q75sm_07_104_010

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q75sm_07_104_010

Page: cote 104, scan 10. Written by tools/done.py from out/progress.log, 2026-12-02 16:01:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:55:51 UTC  PLACES  places=7 pictures=4 his=0 placed_by_map=10
2026-12-02 15:57:17 UTC  CROP  P02 P02_c01.jpg scan_box=803,154,930,263 size=700x601
2026-12-02 15:57:17 UTC  CROP  P03 P03_c01.jpg scan_box=928,362,1373,471 size=700x171
2026-12-02 15:57:17 UTC  CROP  P05 P05_c01.jpg scan_box=589,691,700,765 size=700x467
2026-12-02 15:57:17 UTC  CROP  P06 P06_c01.jpg scan_box=268,811,815,899 size=700x113
2026-12-02 15:57:17 UTC  CROP  P07 P07_c01.jpg scan_box=372,1077,458,1191 size=528x700
2026-12-02 15:57:17 UTC  CROP  P08 P08_c01.jpg scan_box=1377,1028,1670,1136 size=700x258
2026-12-02 15:57:17 UTC  CROP  P10 P10_c01.jpg scan_box=1288,1716,1667,1943 size=700x419
2026-12-02 15:57:18 UTC  CROP  P10 P10_c02.jpg scan_box=312,1821,808,1962 size=700x199
2026-12-02 15:57:18 UTC  CROP  P10 P10_c03.jpg scan_box=735,2069,1297,2343 size=700x341
2026-12-02 15:58:33 UTC  READINGS  places=7 letters=8 seen_sha256=af65e2b45968892690993468c2a380bef811bfff0f9410896d93dadcc16ebdc3
2026-12-02 16:01:28 UTC  APPLY  places=7 changed=5 page_sha256=5cfbf9248095b5d5f819b7ab78726e6401f7eb78e7671cec60d8d27cecffc673 answers_sha256=88dc241f74970a95008606ed379637571308dc4e2aee5baf5c017741b6755941 unknown_commands=0
2026-12-02 16:01:28 UTC  DONE  all conditions hold
```
