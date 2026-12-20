from resources import r
from concurrent.futures import ThreadPoolExecutor
import subprocess

def check(item):
    key, (label,url) = item
    result = subprocess.run(['curl','-Ls','--max-time','16','--proto','=https','-o','/dev/null','-w','%{http_code} %{url_effective}',url],capture_output=True,text=True)
    return f'{key} {result.stdout}'

with ThreadPoolExecutor(6) as pool:
    for line in pool.map(check,r.items()):
        print(line,flush=True)
