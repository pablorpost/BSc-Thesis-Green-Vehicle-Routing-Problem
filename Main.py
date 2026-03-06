import copy
import random
import time
import Instance
import Draw
import IteratedGreedy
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

"""
files = [files[1]]
instances = [instances[1]]
"""
for i in range(len(instances_x)):

    print([i for i in enumerate(instances_x[i].deliver)])
    print([i for i in enumerate(instances_x[i].pickup)])

    """
    print(f"Instance: {inst}")
    t = time.perf_counter()
    sol = Sol(instance)
    SolInitializer.generate_best_random_greedy_sol_out_of(100, sol)
    print(f"\tBest value is {sol.cost}")
    print(f"\tTime: {time.perf_counter() - t}")
    print(f"\tTour: {sol.tour}")
    print("-" * 25)
    """
    t = time.perf_counter()
    sol = Sol(instances_x[i])
    SolInitializer.generate_push_forward_insertion(sol)
    print(f"\tValue is {sol.cost}")
    print(f"\tTime: {time.perf_counter() - t}")
    print(f"\tTour: {sol.tour}")
    """
    Draw.draw_graph(files[i], instances[i], sol.tour, sol.cost)
    for j in range(len(sol.tour)):
        Draw.draw_graph(files[i], instances[i], sol.tour, sol.evaluate_route_list(sol.tour[j]), j)
    
    t = time.perf_counter()
    sol = Sol(instances[i])
    SolInitializer.best_grasp_full_out_of(100, sol, 0.8)
    print(f"\tValue is {sol.cost}")
    print(f"\tTime: {time.perf_counter() - t}")
    print(f"\tTour: {sol.tour}")
    print("Number of routes: ", len(sol.tour))
    print("-"*25)
    Draw.draw_graph(files[i], instances[i], sol.tour, sol.cost)
    for j in range(len(sol.tour)):
        Draw.draw_graph(files[i], instances[i], sol.tour, sol.evaluate_route_list(sol.tour[j]), j)

    t = time.perf_counter()
    sol = Sol(instances[i])
    SolInitializer.best_grasp_pfi_out_of(10, sol, 0.8)
    print(f"{files[i]} - GRASP PFI 10 0.8")
    print(f"{sol.cost:.4f} - {time.perf_counter() - t:.4f} - {len(sol.tour)}")
    """
    t = time.perf_counter()
    sol = IteratedGreedy.ig(sol, 0.25, 25, greedy_des=False, greedy_cons=False)
    print(f"\tValue is {sol.cost}")
    print(f"\tTime: {time.perf_counter() - t}")
    print(f"\tTour: {sol.tour}")
    Draw.draw_graph(files[i], instances_x[i], sol.tour, sol.cost)
    for j in range(len(sol.tour)):
        Draw.draw_graph(files[i], instances_x[i], sol.tour, sol.evaluate_route_list(sol.tour[j]), j)
