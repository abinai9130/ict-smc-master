"""Source-level checks only. Run with python3 check_release.py."""
from itertools import product
from pathlib import Path
import re
s = Path(__file__).with_name("ICT_SMC_Master.pine").read_text()
assert s.startswith("//@version=6")
assert len(re.findall(r"^(?:indicator|strategy|library)\(", s, re.M)) == 1
assert len(re.search(r'shorttitle="([^"]+)"', s)[1]) <= 10
assert s.count("1.0.0") == 4
assert s.count("alert(") == 1 and "alert.freq_once_per_bar_close" in s
combined = s.split("string xTxt = ")[1].split(" ?")[0]
pc = re.search(r"if (i_showPcSweep and .*?)\n", s)[1]
delivery = re.search(r"if (not sameSwingOverlap or not i_showCisd.*?)\n", s)[1].replace("na(z.liqOpenBar)", "missing")
for sameSwingOverlap, i_showPcSweep, i_showSwgSweep, i_showCisd, missing in product([False, True], repeat=5):
    joined = i_showSwgSweep and eval(combined)
    assert (joined or eval(pc)) == i_showPcSweep
    assert not (joined and eval(pc))
    assert eval(delivery) == (not (sameSwingOverlap and i_showCisd and not missing))
limit = int(re.search(r"int maxOff = math.min\(bar_index - startB, (\d+)\)", s)[1])
for start in (1, 500, 501, 2000, 4000):
    for sign in (-1, 1):
        prices = [0] * (start + 2)
        prices[start] = 10 * sign
        prices[start + 1] = 20 * sign
        assert (max if sign > 0 else min)(prices[:min(limit, start)+1]) == 10 * sign
print("32 shared-pivot combinations and 10 synthetic range checks passed")
