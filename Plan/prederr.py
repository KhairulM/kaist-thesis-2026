import re, statistics as st, os, json
D='/home/user/Projects/RLInterceptorDrone/scripts/selfplay/outputs/'
camps={'rls':{0:['thesis-F12-acc-s0','thesis-F14-v2d-acc-rls-26-s0'],100:['thesis-F12-acc-s100','thesis-F14-v2d-acc-rls-26-s100'],200:['thesis-F14-v2d-acc-rls-s200','thesis-F14-v2d-acc-rls-26-s200']},
       'no_rls':{s:[f'thesis-F14-v2d-acc-frozen-s{s}',f'thesis-F14-v2d-acc-frozen-26-s{s}'] for s in (0,100,200)}}
out={}
for arm,by in camps.items():
    for s,cs in by.items():
        stages={}
        for c in cs:
            lines=open(D+c+'_log.txt',errors='ignore').read().split('\n')
            seg=[]
            for l in lines:
                m=re.match(r'\s*train/stats\.adapt_pred_err: (-?[0-9.eE+-]+)', l)
                if m: seg.append(float(m.group(1))); continue
                m=re.search(r'saved checkpoint to .*/(pursuer|evader)_stage(\d+)\.pt', l)
                if m:
                    if m.group(1)=='pursuer' and seg:
                        v=[x for x in seg if x>0]
                        if v: stages[int(m.group(2))]=st.mean(v[len(v)//2:])
                    seg=[]
        out[(arm,s)]=stages
res={}
for (arm,s),stages in out.items():
    ks=sorted(stages); res[f'{arm}_{s}']={k:round(stages[k],4) for k in ks}
    print(arm,s,'stages',ks[:3],'...',ks[-3:], 'n',len(ks))
    print('   ', ' '.join(f'{k}:{stages[k]:.3f}' for k in ks))
json.dump(res,open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'prederr.json'),'w'),indent=1)
