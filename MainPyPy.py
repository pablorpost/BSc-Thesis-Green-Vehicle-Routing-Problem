import copy
import random
import time
import InstancePyPy as Instance
import IteratedGreedy
import IteratedGreedyTuneable
import SolInitializer
from Sol import Sol

seed = 0
random.seed(seed)
files = ["Instances/CMT/vrp/vrpnc1.txt", "Instances/CMT/vrp/vrpnc2.txt", "Instances/CMT/vrp/vrpnc3.txt",
         "Instances/CMT/vrp/vrpnc4.txt", "Instances/CMT/vrp/vrpnc5.txt", "Instances/CMT/vrp/vrpnc6.txt",
         "Instances/CMT/vrp/vrpnc7.txt", "Instances/CMT/vrp/vrpnc8.txt", "Instances/CMT/vrp/vrpnc9.txt",
         "Instances/CMT/vrp/vrpnc10.txt", "Instances/CMT/vrp/vrpnc11.txt", "Instances/CMT/vrp/vrpnc12.txt",
         "Instances/CMT/vrp/vrpnc13.txt", "Instances/CMT/vrp/vrpnc14.txt"]

inst1 = Instance.create_array(files[0])
print(f"{inst1.weight_edge(0, 1):.4f} should be about 13.8924")
print(f"{inst1.weight_edge(5, 2):.4f} should be about 21.0238\n")
instances_x = [Instance.create_array(inst) for inst in files]
instances_y = [Instance.create_array(inst) for inst in files]
for instance in instances_y:
    aux = copy.copy(instance.deliver)
    instance.deliver = copy.copy(instance.pickup)
    instance.pickup = aux

instances_turcos = []
instances_turcos.append(instances_x[0])
instances_turcos.append(instances_y[0])
instances_turcos.append(instances_x[1])
instances_turcos.append(instances_y[1])
instances_turcos.append(instances_x[2])
instances_turcos.append(instances_y[2])
instances_turcos.append(instances_x[3])
instances_turcos.append(instances_y[3])
instances_turcos.append(instances_x[4])
instances_turcos.append(instances_y[4])
instances_turcos.append(instances_x[10])
instances_turcos.append(instances_y[10])
instances_turcos.append(instances_x[11])
instances_turcos.append(instances_y[11])
names = ["CMT1X", "CMT1Y", "CMT2X", "CMT2Y", "CMT3X", "CMT3Y", "CMT4X", "CMT4Y", "CMT5X", "CMT5Y", "CMT11X", "CMT11Y", "CMT12X", "CMT12Y"]
TFCC = [745.10, 742.21, 1155.69, 1124.92, 1177.70, 1224.17, 1446.85, 1462.87, 1803.86, 1785.54, 1529.96, 1478.03, 1111.18, 1150.35]
times = [2.2, 3.2, 18.1, 19.6, 23.2, 22.7, 162.2, 167.5, 229.6, 203.7, 94.9, 154.3, 51.2, 56.2]
devTFCC = []
devST = []

print(f"\n\n\n\nIteratedGreedy β=0.3238 Δ=20 gd=False gc=True c=2")
print(f"IteratedGreedy β=0.4124 Δ=20 gd=False gc=True c=2")
print(f"IteratedGreedy β=0.3303 Δ=20 gd=False gc=True c=1 c_n=100")
print(f"IteratedGreedy β=0.4542 Δ=18 gd=False gc=True c=4 c_n=15 c_alpha=0.1068")
print(f"IteratedGreedy β=0.3926 Δ=18 gd=False gc=True c=2")
print(f"\nIteratedGreedy β=0.4129 Δ=35 gd=False gc=True c=2\n")
for inst in range(len(instances_turcos)):

    """print([i for i in enumerate(instances_x[i].deliver)])
    print([i for i in enumerate(instances_x[i].pickup)])
    """
    """
    t = time.perf_counter()
    sol = Sol(instances_x[i])
    SolInitializer.generate_best_random_sol_out_of(700, sol)
    print(f"\tBest value is {sol.cost}")
    print(f"\tTime: {time.perf_counter() - t}")
    print(f"\tTour: {sol.tour}")
    print(f"Is? {[sol.feasible_route(i) for i in range(len(sol.tour))]}")
    t = time.perf_counter()
    IteratedGreedy.ig(sol, 0.4668, 47, greedy_des=False, greedy_cons=False)
    print(f"\tBest value is {sol.cost}")
    print(f"\tTime: {time.perf_counter() - t}")
    print(f"\tTour: {sol.tour}")
    print(f"Is? {[sol.feasible_route(i) for i in range(len(sol.tour))]}")
    input()
    """
    """
    t = time.perf_counter()
    sol = Sol(instances_x[i])
    SolInitializer.generate_best_random_sol_out_of(100, sol)
    print(f"\tBest value is {sol.cost}")
    print(f"\tTime: {time.perf_counter() - t}")
    print(f"\tTour: {sol.tour}")
    print(f"Is? {[sol.feasible_route(i) for i in range(len(sol.tour))]}")
    input()

    t = time.perf_counter()
    sol = Sol(instances_x[i])
    SolInitializer.generate_push_forward_insertion(sol)
    print(f"\tValue is {sol.cost}")
    print(f"\tTime: {time.perf_counter() - t}")
    print(f"\tTour: {sol.tour}")
    print(f"Is? {[sol.feasible_route(i) for i in range(len(sol.tour))]}")
    input()

    t = time.perf_counter()
    sol = Sol(instances_x[i])
    SolInitializer.best_grasp_full_out_of(100, sol, 0.8)
    print(f"\tValue is {sol.cost}")
    print(f"\tTime: {time.perf_counter() - t}")
    print(f"\tTour: {sol.tour}")
    print("Number of routes: ", len(sol.tour))
    print(f"Is? {[sol.feasible_route(i) for i in range(len(sol.tour))]}")
    input()

    t = time.perf_counter()
    sol = Sol(instances_x[i])
    SolInitializer.best_grasp_pfi_out_of(10, sol, 0.8)
    print(f"{files[i]} - GRASP PFI 10 0.8")
    print(f"{sol.cost:.4f} - {time.perf_counter() - t:.4f} - {len(sol.tour)}")
    print(f"Is? {[sol.feasible_route(i) for i in range(len(sol.tour))]}")
    input()
    """
    t = time.perf_counter()
    sol = Sol(instances_turcos[inst])
    sol = IteratedGreedyTuneable.ig(sol, 0.4129, 35, greedy_des=False, greedy_cons=True, constructor=2)
    """
    print(f"\tValue is {sol.cost}")
    print(f"\tTime: {time.perf_counter() - t}")
    print(f"\tTour: {sol.tour}")
    print(f"Is? {[sol.feasible_route(i) for i in range(len(sol.tour))]}")
    input()
    """
    devTFCC.append(100*(sol.cost-TFCC[inst])/TFCC[inst])
    devST.append(100*(time.perf_counter() - t - times[inst])/times[inst])
    print(f"{names[inst]}  ->  TFCC: {sol.cost:.2f} | ST(s): {time.perf_counter() - t:.2f} | devTFCC: {'+' if devTFCC[-1] >= 0 else ''}{devTFCC[-1]:.2f}% | devST: {'+' if devST[-1] >= 0 else ''}{devST[-1]:.2f}%")

meanTFCC = sum(devTFCC)/len(devTFCC)
meanST = sum(devST)/len(devST)
print(f"\nMean devTFCC: {'+' if meanTFCC >= 0 else ''}{meanTFCC:.2f}%")
print(f"Mean devST: {'+' if meanST >= 0 else ''}{meanST:.2f}%")
