# Run 231 — A bounded test of prefix 11

For the rank-ten problem of [Run 230](rank230.md), the cheapest remaining
seven-prime prefix by that run's survey is **5, 7, 11, 13, 17, 19, 71**:
its 34 eighth-prime choices have 25,753 ninth-prime candidates in total.

The [log](rank231.log) records a serial run of the unchanged Run 230
script, limited to 25 CPU seconds. It completed eighth primes 73 and 79,
covering 12,355 ninth-prime supports, 1,382,587 last-prime boxes and
678,081 complete boxes, without a hit. The process reached its CPU limit
before finishing the next eighth-prime choice. Only the finished lines
certify coverage; this does not exclude the prefix.

Reproduce from this directory with assertions enabled:

```sh
ssh drewdesktop wsl.exe -d Ubuntu -- nice -n 17 python3 - 25 first 11 < rank230.py
```
