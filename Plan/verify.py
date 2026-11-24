import json, statistics as st, sys
R='/home/user/Projects/RLInterceptorDrone/experiments/thesis/'
F14=R+'F14_generalization_sp/'; EV=F14+'evals/'
S=[0,100,200]
out=[]
def p(s=''): out.append(s)
def verdict(d):
    m=sum(d)/3
    same=all(x>0 for x in d) or all(x<0 for x in d)
    return 'Notable' if abs(m)>=0.05 and same else 'Inconclusive'
def row(name, vals, fmt='{:.3f}', diff=False):
    m=sum(vals)/3; sd=st.stdev(vals)
    f=(lambda x: ('{:+.3f}'.format(x))) if diff else (lambda x: fmt.format(x))
    v=verdict(vals) if diff else ''
    return f'| {name} | ' + ' | '.join(f(x) for x in vals) + f' | {f(m)} ± {sd:.3f} | {v} |'
H='| Quantity | Seed 0 | Seed 100 | Seed 200 | Mean ± SD | Verdict (0.05 rule) |\n|---|---:|---:|---:|---:|---|'

# ---------- F15 ----------
f15=json.load(open(R+'F15_switch_baseline/results.json'))
sm=f15['switch_means_by_seed']
def g(model,key): return [sm[model][str(s)][key] for s in S]
fixed={}
for r in f15['records']:
    if r['kind']=='fixed':
        fixed.setdefault((r['model'],r['seed']),[]).append(r)
def fx(model,key): return [sum(x[key] for x in fixed[(model,s)])/len(fixed[(model,s)]) for s in S]
p('## A. F15: evaders that switch strategy (0.10 m)'); p()
p('Post-switch metrics count only episodes still running at the switch. Means are over directions and switch times, as stored in `switch_means_by_seed`. Fixed controls average the two fixed opponents per seed.'); p()
p(H)
keys=[('post_switch_capture','Post-switch capture'),('failure_penalized_post_switch_capture_time_s','Failure-penalized capture time (s)'),('post_switch_neutralization','Post-switch J'),('full_episode_j','Full-episode J'),('alive_fraction_at_switch','Alive at switch')]
for m in ['f8','rls','rls_frozen','no_rls']:
    for k,n in keys: p(row(f'{m}: {n}', g(m,k), fmt='{:.2f}' if k.endswith('_s') else '{:.3f}'))
    p(row(f'{m}: Fixed-evader capture', fx(m,'fixed_capture')))
    p(row(f'{m}: Fixed-evader J', fx(m,'fixed_j_r010')))
p()
p('Paired differences (same seed):'); p(); p(H)
def d(a,b,k,src=g): x=src(a,k); y=src(b,k); return [i-j for i,j in zip(x,y)]
p(row('Post-switch capture, RLS − F8', d('rls','f8','post_switch_capture'), diff=True))
p(row('Failure-penalized time, RLS − F8 (s)', d('rls','f8','failure_penalized_post_switch_capture_time_s'), diff=True))
p(row('Post-switch J, RLS − F8', d('rls','f8','post_switch_neutralization'), diff=True))
p(row('Fixed-evader capture, RLS − F8', d('rls','f8','fixed_capture',fx), diff=True))
p(row('Fixed-evader J, RLS − F8', d('rls','f8','fixed_j_r010',fx), diff=True))
p(row('Post-switch J, RLS − no-RLS', d('rls','no_rls','post_switch_neutralization'), diff=True))
p(row('Post-switch capture, RLS − no-RLS', d('rls','no_rls','post_switch_capture'), diff=True))
p(row('Post-switch J, live − frozen RLS', d('rls','rls_frozen','post_switch_neutralization'), diff=True))
p(row('Post-switch capture, live − frozen RLS', d('rls','rls_frozen','post_switch_capture'), diff=True))
p(row('Failure-penalized time, live − frozen (s)', d('rls','rls_frozen','failure_penalized_post_switch_capture_time_s'), diff=True))
p(row('Post-switch J, no-RLS − F8', d('no_rls','f8','post_switch_neutralization'), diff=True))
p()
p('Note: the failure-penalized-time verdict uses the same 0.05 threshold in seconds, which is not meaningful; read its signs only.'); p()

# ---------- F14 G1 / own exploitability ----------
base=json.load(open(F14+'baseline_results.json'))['metrics']['r0.10']
f8={s: base['f8'][f'thesis-F8b-roncero-s{s}'] for s in S}
C=json.load(open(F14+'stageC_results.json'))['metrics_r0.10']
E=json.load(open(F14+'stageE_results.json'))['metrics_r0.10']
def arm(D,a,k): 
    v=D[a]; ks=sorted(v, key=lambda x:int(str(x).split('-s')[-1]) if '-s' in str(x) else int(x))
    return [v[x][k] for x in ks]
def f8v(k): return [f8[s][k] for s in S]
p('## B. F14: generalization and own-rules exploitability (0.10 m)'); p()
p('F8 per seed from `baseline_results.json`. Gaps below are paired by seed; `stageE_summary.md` instead subtracts F8\'s 3-seed mean.'); p()
p(H)
for k,n in [('g1','G1'),('strong_j','Strong-set J'),('cross_j','Cross-campaign J'),('own_exploitability','Own-rules exploitability')]:
    p(row(f'F8 (26): {n}', f8v(k)))
    for lab,D,a in [('RLS (26)',E,'rls'),('no-RLS (26)',E,'no_rls'),('plain v2d (13)',C,'plain'),('RLS (13)',C,'rls'),('no-RLS (13)',C,'no_rls')]:
        p(row(f'{lab}: {n}', arm(D,a,k)))
p(); p('Paired differences:'); p(); p(H)
def dd(x,y): return [i-j for i,j in zip(x,y)]
p(row('G1, RLS(26) − F8', dd(arm(E,'rls','g1'),f8v('g1')), diff=True))
p(row('Strong-set J, RLS(26) − F8', dd(arm(E,'rls','strong_j'),f8v('strong_j')), diff=True))
p(row('Cross J, RLS(26) − F8 (not bank-matched)', dd(arm(E,'rls','cross_j'),f8v('cross_j')), diff=True))
p(row('Own exploitability, F8 − RLS(26)', dd(f8v('own_exploitability'),arm(E,'rls','own_exploitability')), diff=True))
p(row('Own exploitability, plain(13) − RLS(13)', dd(arm(C,'plain','own_exploitability'),arm(C,'rls','own_exploitability')), diff=True))
p(row('Own exploitability, F8 − plain(13)', dd(f8v('own_exploitability'),arm(C,'plain','own_exploitability')), diff=True))
p(row('Own exploitability, no-RLS(13) − RLS(13)', dd(arm(C,'no_rls','own_exploitability'),arm(C,'rls','own_exploitability')), diff=True))
p(row('Own exploitability, no-RLS(26) − RLS(26)', dd(arm(E,'no_rls','own_exploitability'),arm(E,'rls','own_exploitability')), diff=True))
p(row('G1, RLS(26) − no-RLS(26)', dd(arm(E,'rls','g1'),arm(E,'no_rls','g1')), diff=True))
p(row('G1, RLS(13) − no-RLS(13)', dd(arm(C,'rls','g1'),arm(C,'no_rls','g1')), diff=True))
p(row('G1, plain(13) − RLS(13)', dd(arm(C,'plain','g1'),arm(C,'rls','g1')), diff=True))
p(row('Strong-set J, plain(13) − RLS(13)', dd(arm(C,'plain','strong_j'),arm(C,'rls','strong_j')), diff=True))
p(row('G1, no-RLS(26) − F8', dd(arm(E,'no_rls','g1'),f8v('g1')), diff=True))
p()

# ---------- common thesis-rule attacker ----------
files={'F8 (26)':[f'thesis-F8b-roncero-s{s}_thesis_exploiter.json' for s in S],
 'plain v2d (13)':['thesis-F11v2d-s0_thesis_exploiter.json','thesis-F11v2d-s100_thesis_exploiter.json','thesis-F14-v2d-short-s200_thesis_exploiter.json'],
 'RLS (13)':['thesis-F12-acc-s0_stageC_thesis.json','thesis-F12-acc-s100_stageC_thesis.json','thesis-F14-v2d-acc-rls-s200_stageC_thesis.json'],
 'no-RLS (13)':[f'thesis-F14-v2d-acc-frozen-s{s}_stageC_thesis.json' for s in S],
 'RLS (26)':[f'thesis-F14-v2d-acc-rls-26-s{s}_stageE_thesis.json' for s in S],
 'no-RLS (26)':[f'thesis-F14-v2d-acc-frozen-26-s{s}_stageE_thesis.json' for s in S]}
def load(fn):
    m=json.load(open(EV+fn))['matchups']
    if len(m)!=1: print('WARN',fn,len(m),file=sys.stderr)
    x=list(m.values())[0]; return x['neutralization_rate'], x['outcomes']['pursuer_crash'], x['episodes']
p('## C. F14: common thesis-rule attacker (0.10 m)'); p()
p('This result is not reported in RESULTS.md for the estimator arms; it is tabulated here directly from `F14_generalization_sp/evals/`.'); p()
p(H)
CA={}
for a,fs in files.items():
    v=[load(f) for f in fs]; CA[a]=v
    p(row(f'{a}: J', [x[0] for x in v])); p(row(f'{a}: pursuer crash', [x[1] for x in v]))
p(); p(H)
p(row('J, RLS(26) − F8', dd([x[0] for x in CA['RLS (26)']],[x[0] for x in CA['F8 (26)']]), diff=True))
p(row('J, RLS(13) − plain(13)', dd([x[0] for x in CA['RLS (13)']],[x[0] for x in CA['plain v2d (13)']]), diff=True))
p(); p('Episodes per common-attacker evaluation: ' + ', '.join(f'{a} {[x[2] for x in v]}' for a,v in CA.items()))
print('\n'.join(out))
