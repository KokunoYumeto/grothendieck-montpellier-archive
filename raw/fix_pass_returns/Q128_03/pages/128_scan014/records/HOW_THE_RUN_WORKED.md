# How the run worked: Q128_03_128_014

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q128_03_128_014

Page: cote 128, scan 14. Written by tools/done.py from out/progress.log, 2026-12-02 13:17:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:43:47 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=15
2026-12-02 12:44:51 UTC  CROP  P01 P01_c01.jpg scan_box=689,126,799,189 size=700x401
2026-12-02 12:44:51 UTC  CROP  P02 P02_c01.jpg scan_box=1070,145,1141,190 size=700x444
2026-12-02 12:44:51 UTC  CROP  P03 P03_c01.jpg scan_box=1187,223,1264,294 size=700x645
2026-12-02 12:44:51 UTC  CROP  P05 P05_c01.jpg scan_box=1373,566,1614,695 size=700x375
2026-12-02 12:44:51 UTC  CROP  P06 P06_c01.jpg scan_box=1452,629,1598,695 size=700x316
2026-12-02 12:44:52 UTC  CROP  P09 P09_c01.jpg scan_box=457,1005,907,1191 size=700x289
2026-12-02 12:44:52 UTC  CROP  P11 P11_c01.jpg scan_box=685,1333,802,1400 size=700x401
2026-12-02 12:44:52 UTC  CROP  P15 P15_c01.jpg scan_box=358,1533,746,1617 size=700x152
2026-12-02 12:44:52 UTC  CROP  X01 X01_c01.jpg scan_box=785,332,984,411 size=700x278 on=G01
2026-12-02 12:46:00 UTC  READINGS  places=8 letters=15 seen_sha256=9b0bf584e452cf1b7b28607a330b8fe169580a430adca54809f70f58e9dcf88f
2026-12-02 12:48:00 UTC  APPLY  places=8 changed=4 page_sha256=058efa8df450fb56be4dafb149cf3dc0cc431a6c39b7969011d67d64b3fc7f41 answers_sha256=4b9ba52454d75e0010f71d24bf79968e6ca1e88aa43f0997e94c7bc1c653f814 unknown_commands=0
2026-12-02 12:48:01 UTC  DONE  all conditions hold
2026-12-02 13:17:17 UTC  DONE  all conditions hold
```
