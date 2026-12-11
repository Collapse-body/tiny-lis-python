from bisect import bisect_left
import os

# tails[k]: smallest possible last value of a strictly increasing
# subsequence of length k + 1. bisect_left puts each value in the
# first slot it can improve; the slice assignment appends at the end.
for name in os.listdir("/input"):
    nums = iter(map(int, open("/input/" + name).read().split()))
    out = []
    for _ in range(next(nums)):
        tails = []
        for _ in range(next(nums)):
            x = next(nums)
            i = bisect_left(tails, x)
            tails[i:i + 1] = [x]
        out.append(str(len(tails)))
    os.makedirs("/output", exist_ok=True)
    open("/output/" + name[:-3] + ".out", "w").write("\n".join(out) + "\n")
