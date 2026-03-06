import argparse
import Sol
import IteratedGreedyTuneable as IteratedGreedy
import InstancePyPy as Instance
import random

def str_to_bool(s):
    if s=="True":
        return 1
    if s=="False":
        return 0
    raise "Not a boolean"

def str_to_int(i):
    return int(i)

def str_to_float(f):
    return float(f)

parser = argparse.ArgumentParser()
parser.add_argument("config", type=int)
parser.add_argument("instance", type=int)
parser.add_argument("seed", type=int)
parser.add_argument("--beta", type=str)
parser.add_argument("--delta", type=str)
parser.add_argument("--gd", type=str)
parser.add_argument("--gc", type=str)
parser.add_argument("--c", type=str)
parser.add_argument("--cn", type=str)
parser.add_argument("--calpha", type=str)
parser.add_argument("file", type=str)
args = parser.parse_args()
const_n = 0
const_alpha = 0
if (args.beta):
    beta = str_to_float(args.beta)
else:
    raise "Missing beta"
#if (args.delta):
#    delta = str_to_int(args.delta)
#else:
#    raise "Missing delta"
if (args.gd):
    gd = str_to_bool(args.gd)
else:
    raise "Missing greedy destruction"
if (args.gc):
    gc = str_to_bool(args.gc)
else:
    raise "Missing greedy construction"
if(args.c):
    const = str_to_int(args.c)
    if(const==0 or const==1 or const==3 or const==4):
#        if(args.cn):
#            const_n = str_to_int(args.cn)
#        else:
#            raise "Missing constructor n"
        if(const==3 or const==4):
            if(args.calpha):
                const_alpha = str_to_float(args.calpha)
            else:
                raise "Missing constructor alpha"
        elif(args.calpha):
            raise "Not required constructor alpha"
    elif(args.cn):
        raise "Not required constructor n"
else:
    raise "Missing constructor"
if(args.file):
    file = args.file
else:
    raise "Missing instance file"
random.seed(args.seed)

instance = Instance.create_array(file)

delta = 12
const_n = 100

sol = Sol.Sol(instance)
sol = IteratedGreedy.ig(sol, beta, delta, greedy_des=gd, greedy_cons=gc, constructor=const, constructor_n=const_n, constructor_alpha=const_alpha)
print(sol.cost)