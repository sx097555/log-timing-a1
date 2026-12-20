import re,os
g=os.listdir('/input')[0]
open('/output/'+g[:-2]+'out','w').write(str(sum(map(int,re.findall('took=(\d{1,30})ms',open('/input/'+g).read())))))