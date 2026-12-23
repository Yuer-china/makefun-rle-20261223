import sys,re
s=sys.stdin.read().strip()
sys.stdout.write(''.join(c+str(len(m.group())) for c,m in ((m.group()[0],m) for m in re.finditer(r'(.)\1*',s))))



