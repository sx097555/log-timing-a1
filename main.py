import re,os
f=os.listdir('/input')[0]
open('/output/'+f[:-2]+'out','w').write(str(sum(map(int,re.findall('took=(\d{1,30})ms',open('/input/'+f).read())))))