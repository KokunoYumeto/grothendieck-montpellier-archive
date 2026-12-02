# How the run worked: Q10s_04_10_052

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q10s_04_10_052

Page: cote 10, scan 52. Written by tools/done.py from out/progress.log, 2026-12-02 15:44:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 1 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 1 |
| open | 2 |

| decided by | places |
|---|---|
| SENSE | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 1 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:40:34 UTC  PLACES  places=4 pictures=7 his=1 placed_by_map=32
2026-12-02 15:41:50 UTC  CROP  P01 P01_c01.jpg scan_box=866,267,986,334 size=700x391
2026-12-02 15:41:51 UTC  CROP  P01 P01_c02.jpg scan_box=215,339,368,402 size=700x288
2026-12-02 15:41:51 UTC  CROP  P28 P28_c01.jpg scan_box=216,1927,337,1981 size=700x312
2026-12-02 15:41:51 UTC  CROP  P31 P31_c01.jpg scan_box=1377,1991,1512,2065 size=700x384
2026-12-02 15:41:51 UTC  CROP  P32 P32_c01.jpg scan_box=209,2087,263,2139 size=700x674
2026-12-02 15:42:18 UTC  CROP  P01 P01_c03.jpg scan_box=634,196,805,257 size=700x250
2026-12-02 15:42:48 UTC  READINGS  places=4 letters=5 seen_sha256=a20b1fbe5641d3269fb22ddb9ed20614fbe3b0a2019f35d43c5df758cc66a78e
2026-12-02 15:43:30 UTC  CROP  P21 P21_c01.jpg scan_box=1069,1722,1231,1858 size=700x588 on=G06
2026-12-02 15:44:39 UTC  APPLY  places=4 changed=1 page_sha256=f886275a4699e8d2d62444a58f0f94035db8b49b92c700c2cab8fbddf717f21e answers_sha256=3f2d00d6b7da5456643c909096ce80cac9fc949af215a9fccd727f1b8fa3b155 unknown_commands=1
2026-12-02 15:44:39 UTC  DONE  all conditions hold
```
