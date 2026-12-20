import re,os
f=os.listdir('/input')[0]
open('/output/'+f[:-2]+'out','w').write(str(sum(map(int,re.findall('took=([0-9]{1,30})ms',open('/input/'+f).read())))))