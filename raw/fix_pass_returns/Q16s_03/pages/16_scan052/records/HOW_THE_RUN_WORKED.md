# How the run worked: Q16s_03_16_052

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q16s_03_16_052

Page: cote 16, scan 52. Written by tools/done.py from out/progress.log, 2026-12-02 15:57:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 3 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 5 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

3 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SKELETON | 1 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |

Flags (out/flags.tsv): 5.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:53:59 UTC  PLACES  places=3 pictures=3 his=0 placed_by_map=11
2026-12-02 15:54:51 UTC  CROP  P01 P01_c01.jpg scan_box=578,405,706,452 size=700x257
2026-12-02 15:54:51 UTC  CROP  P12 P12_c01.jpg scan_box=30,2038,138,2142 size=700x674
2026-12-02 15:54:52 UTC  CROP  P13 P13_c01.jpg scan_box=1408,206,1639,314 size=700x327
2026-12-02 15:54:52 UTC  CROP  P07 P07_c01.jpg scan_box=381,791,613,856 size=700x196
2026-12-02 15:54:52 UTC  CROP  X01 X01_c01.jpg scan_box=686,1621,854,1673 size=700x217 on=G03
2026-12-02 15:55:27 UTC  READINGS  places=3 letters=5 seen_sha256=bb60a09050de77beab88311b6a35558bb7d132cf939a95865d81ca296489c3ca
2026-12-02 15:57:16 UTC  APPLY  places=3 changed=0 page_sha256=6112a81dc60198a536d77ff1eaad7e27dd237604d5ca7cb52b40a3ac76cfbf2f answers_sha256=415103995c6989a622c580777d71b875a4fa29e715b07554a952e6385fc3389e unknown_commands=0
2026-12-02 15:57:16 UTC  DONE  all conditions hold
```
