import json,re,sys,html
ids=[int(x) for x in sys.argv[2:]]; pat=sys.argv[1]
Q={d['id']:d for d in json.load(open('Q.json'))}
for i in ids:
    d=Q[i]; c=d['content']['raw']
    print('\n#####',i,d['title']['raw'],'| Y:',d['meta'].get('_yoast_wpseo_title'),'| D:',d['meta'].get('_yoast_wpseo_metadesc'),'|','divi' if '[et_pb' in c else 'html')
    for b in re.split(r'(?<=</p>)|(?<=</li>)|(?<=</tr>)|(?<=</h2>)|(?<=</h3>)|(?<=</h4>)',c):
        if re.search(pat,b):
            s=re.sub(r'\s+',' ',re.sub(r' (?:style|class|id|data-[a-z-]+|target|rel|tabindex)="[^"]*"','',b)).strip()
            s=re.sub(r'^\[et_pb_section.*?\]<','<',s)
            print('·',s[:520])
