import sys, json, time, importlib.util, os
def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
new = load('/home/user/open-math-lean/problems/001-mp-spread/extension-k6/lib_k.py', 'lnew')
old = load('/tmp/k1/lib_k_old.py', 'lold')
for f in sys.argv[1:]:
    F = [tuple(x) for x in json.load(open(f))['faces']]
    Lr = int(os.environ.get("LR", "0")) or None
    t = time.time(); a = new.caps_of(F, Lr); t1 = time.time() - t
    t = time.time(); b = old.caps_of(F, Lr); t2 = time.time() - t
    key = lambda o: [(c, sorted(S), sorted(map(tuple, fs)), x, sorted(d.items())) for c, S, fs, x, d in o]
    print(os.path.basename(f), len(a), len(b), key(a) == key(b), 'new %.1fs old %.1fs' % (t1, t2), flush=True)
