"""Generate private local artifacts. Run at the repository root."""
import json
from pathlib import Path
import secrets
import shutil
import subprocess
import sys
import struct
panel=Path('.panel')
panel.mkdir(exist_ok=True)
shutil.copy('monitor.html',panel)
secret=Path('firmware/bench/secrets.h')
if not secret.exists():
    with secret.open('x') as out:
        out.write('#define AP_PASSWORD "'+secrets.token_hex(10)+'"\n')
if '--build' not in sys.argv:
    sys.exit(0)
for cmd in (['pio','run'],['pio','run','-t','buildfs']):
    subprocess.run(cmd,check=True)
root=Path('.pio/build/bench')
parts=(root/'partitions.bin').read_bytes()
offsets={}
for i in range(0,len(parts)-31,32):
    magic,kind,sub,offset,size=struct.unpack_from('<HBBII',parts,i)
    if magic!=0x50AA:
        break
    offsets[kind,sub]=(offset,size)
app=offsets[0,16]
fs=offsets[1,130]
ota=offsets[1,0]
boot=Path.home()/'.platformio/packages/framework-arduinoespressif32/tools/partitions/boot_app0.bin'
images=[(root/'bootloader.bin',(4096,28672)),(root/'partitions.bin',(32768,4096)),
        (boot,ota),(root/'firmware.bin',app),(root/'littlefs.bin',fs)]
dest=Path('.local-install')
dest.mkdir(exist_ok=True)
entries=[]
for path,(address,limit) in images:
    if not 0<path.stat().st_size<=limit:
        raise ValueError(path)
    shutil.copy(path,dest)
    entries.append(dict(path=path.name,offset=address))
(dest/'build.json').write_text(json.dumps(dict(name='Szklarnia Bench',version='0.1.0',
    builds=[dict(chipFamily='ESP32',parts=entries)])))
shutil.copy('installer/index.html',dest)
