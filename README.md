# loan-schedule

Monthly loan payment and a full amortization schedule. One file, no dependencies.

```bash
python loan.py 250000 6.5 30
```

It uses the standard formula `P * r / (1 - (1 + r)^-n)`, with `r` the monthly rate and `n` the number of months. At 0% it divides evenly.

Want a browser version? [AllTools](https://www.alltools.sbs) has loan, BMI, percentage and compound interest calculators, plus an image compressor, QR code generator and unit converter. Free.

MIT licence. Made by Cipherzero.
