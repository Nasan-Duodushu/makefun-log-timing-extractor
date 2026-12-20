import os,re
e=os.getenv;i=e('MAKEFUN_INPUT_DIR','/input');f=os.listdir(i)[0]
open(e('MAKEFUN_OUTPUT_DIR','/output')+'/'+f[:-2]+'out','w').write(str(sum(map(int,re.findall(rb'took=(\d+)ms',open(i+'/'+f,'rb').read())))))