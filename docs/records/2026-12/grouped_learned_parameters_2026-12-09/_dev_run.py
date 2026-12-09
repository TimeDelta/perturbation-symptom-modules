import sys
p='/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/grouped_params_1209/identifiability_checks.py'
g={'__name__':'dev'}
exec(compile(open(p).read(),p,'exec'),g)
for s in sys.argv[1:]:
    g['sec_'+s]()
