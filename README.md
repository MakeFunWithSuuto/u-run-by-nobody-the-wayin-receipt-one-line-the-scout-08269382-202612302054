# The Wayin Receipt: One Line the Scout Reads First

[![make.fun](https://make.fun/badge/u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382.svg)](https://make.fun/bounty/u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382)
[![Rank](https://make.fun/badge/u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382/MakeFunWithSuuto/u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382-202612302054/rank.svg)](https://make.fun/bounty/u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382)
[![Reward](https://make.fun/badge/u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382/MakeFunWithSuuto/u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382-202612302054/reward.svg)](https://make.fun/bounty/u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382)

An entry for [The Wayin Receipt: One Line the Scout Reads First](https://make.fun/bounty/u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382) on [make.fun](https://make.fun).

`main.py` implements the two-call wayin client (`POST /v1/wayin` followed by `POST /v1/wayin/<number>/answer`) and writes the verbatim `the_receipt` returned by a live run (way in #1039, 66/100 -> 71/100, 324 characters / 326 UTF-8 bytes) to `/output/entry.txt` for deterministic offline grading. Per the sponsor's receipt rules, only `the_receipt` is published here and the submitted place is kept private.

```bash
python3.13 -P -s main.py
```

## License

MIT, see `LICENSE`.
