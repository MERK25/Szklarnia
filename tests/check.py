import json
import pathlib
import subprocess
import sys
import tempfile
sys.path.insert(0, ".")
from pi.bridge import normalize, messages

html = pathlib.Path("index.html").read_text()
fn = html.split("function obliczWilgotnosc", 1)[1].split("\n}", 1)[0]
cases = [(r, a, w) for a, w in [(3200, 1400), (1500, 3100), (2000, 2000)]
         for r in range(4096)]
cases += [(2300, 3200, 1400), (2000, -1, 2000), (1700, 4096, 1000)]
expected = [normalize(dict(raw_adc=r, air_val=a, water_val=w)).get("soil", -1)
            for r, a, w in cases]
assert expected[-3:] == [50, -1, -1]
assert expected[3200] == 0 and expected[1400] == 100
assert expected[99] == expected[4001] == expected[8192+2000] == -1
js = "function obliczWilgotnosc" + fn + "\n}\n" + """
const input=JSON.parse(require('fs').readFileSync(0,'utf8'));
console.log(JSON.stringify(input.map(([raw_adc,air_val,water_val]) =>
  obliczWilgotnosc({raw_adc,air_val,water_val}) ?? -1)));
"""
assert json.loads(subprocess.check_output(["node","-e",js],input=json.dumps(cases),text=True)) == expected
with tempfile.TemporaryDirectory() as d:
    subprocess.check_call(["g++","-std=c++11","-Ilib/Soil/src","tests/soil.cpp","-o",d+"/test"])
    result = subprocess.check_output([d+"/test"],text=True,
        input="".join("%d %d %d\n" % row for row in cases))
    assert list(map(int,result.split())) == expected
assert normalize({"voltage":float("nan"),"temp":-127,"air_hum":102}) == {}
events=list(messages("lab", {"soil":50}))
assert [e for e in events if not e[2]] == [("szklarnia/lab/soil","50",False)]
assert all(json.loads(v)["expire_after"]==95 for t,v,r in events if r)
print(len(cases), "calibration vectors passed in JS, Python and C++. MQTT payload checks passed.")
