import copy
import random
import time
import InstancePyPy as Instance
import IteratedGreedyTuneable
from Sol import Sol
import matplotlib.pyplot as plt

files = ["Instances/CMT/vrp/vrpnc1.txt", "Instances/CMT/vrp/vrpnc2.txt", "Instances/CMT/vrp/vrpnc3.txt",
         "Instances/CMT/vrp/vrpnc4.txt", "Instances/CMT/vrp/vrpnc5.txt", "Instances/CMT/vrp/vrpnc6.txt",
         "Instances/CMT/vrp/vrpnc7.txt", "Instances/CMT/vrp/vrpnc8.txt", "Instances/CMT/vrp/vrpnc9.txt",
         "Instances/CMT/vrp/vrpnc10.txt", "Instances/CMT/vrp/vrpnc11.txt", "Instances/CMT/vrp/vrpnc12.txt",
         "Instances/CMT/vrp/vrpnc13.txt", "Instances/CMT/vrp/vrpnc14.txt"]
instances_x = [Instance.create_array(inst) for inst in files]
instances_y = [Instance.create_array(inst) for inst in files]
all_instances = instances_x + instances_y
values = list(range(51))
times = []
costs = []

for i in values:
    times_val = []
    costs_val = []
    print("----------"+str(i)+"----------")
    for j in range(len(all_instances)):
        t = time.perf_counter()
        sol = Sol(all_instances[j])
        IteratedGreedyTuneable.ig(sol, 0.4129, i, False, True, 2)
        costs_val.append(sol.cost)
        times_val.append(time.perf_counter() - t)
        print(files[j//2][18:-3]+("X" if j%2==0 else "Y"))
    costs.append((sum(costs_val)/len(costs_val)))
    times.append((sum(times_val)/len(times_val)))
    print("Average cost: "+str(costs[-1]))
    print("Average time: "+str(times[-1]))

plt.figure(0)
plt.plot(values, costs, "ob--")
plt.xlabel("Delta")
plt.ylabel("Average Cost")
plt.savefig("costs.png")
plt.figure(1)
plt.plot(values, times, "ob--")
plt.xlabel("Delta")
plt.ylabel("Average Time (s)")
plt.savefig("times.png")
