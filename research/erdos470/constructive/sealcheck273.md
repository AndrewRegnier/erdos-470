# Run 273 read-only readiness check

No seal, sync or final validation performed. The original
[manifest](last17/inputs.sha256) and [validator](validate17.py)
had identical SHA-256 hashes here and in ~/last17_work on WSL.
All eight absolute /tmp/r7build paths on the Mac had the hashes
in the manifest. WSL lacked a17, p17, tinyA17, tinyP17 and
seal17.py, and its four Linux mesh and farfinal binaries differed
from the sealed Mac binaries. Preserve that distinction when
documenting execution. A successful Mac input check would not
authenticate which binaries ran on WSL.

[seal17.py](seal17.py) exclusively creates the input manifest.
It is not an output seal. Do not rerun it over an existing manifest.
After both traversals finish, sync the completed output records and
driver logs into the original constructive directory, retaining
the sealed inputs. Check for stale partials and preserve diagnostics.
Run python3 validate17.py --final from that directory without -O.
The command checks the input hashes and complete markers on pool,
full and inclusion, full.err empty, no ERROR in pool.log, six tiny
partitions per traversal, 5,792 P and 5,774 A mesh files, 311 full
files per traversal, widths, full row hashes, counter and timing
sanity, and no mesh/full partials. It reads the expected indexed
records, not an exhaustive inventory of unexpected files. It does
not regenerate the mathematical search or hash the output package.
Wait for exit zero and the final all-records marker before reporting
validation. A separate output digest and Linux provenance are distinct
from those checks. No claim of rank-seven completion here.
