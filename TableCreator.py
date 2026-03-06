import random
import time
import Instance
import SolInitializer
from Sol import Sol
from datetime import datetime


def write_head(functions):
    now = datetime.now()
    dt_string = now.strftime("%d-%m-%Y_%H-%M-%S")
    f = open(rf"Results/results_{dt_string}.md", "w+")
    print(f"Results/results_{dt_string}.md")
    f.write("<style>\n")
    f.write("table, th, td {\n")
    f.write("border: 1px solid black;\n")
    f.write("border-collapse: collapse;\n")
    f.write("}")
    f.write("</style>\n")
    f.write("<table>\n")
    f.write("\t<thead>\n")
    f.write("\t\t<tr>\n")
    f.write("\t\t\t<th style=\"border: 0px \"></th>\n")
    for function in functions:
        f.write(f"\t\t\t<th colspan=3 align=\"center\">{function}</th>\n")
    f.write("\t\t</tr>\n")
    f.write("\t\t<tr>\n")
    f.write("\t\t\t<th>Instance</th>\n")
    for _ in functions:
        f.write("\t\t\t<th>Cost</th>\n")
        f.write("\t\t\t<th>Time (s)</th>\n")
        f.write("\t\t\t<th>Number of routes</th>\n")
    f.write("\t\t</tr>\n")
    f.write("\t</thead>\n")
    f.write("\t<tbody>\n")
    return f


def write_row_start(f, instr, solr, timer):
    f.write("\t\t<tr>\n")
    f.write(f"\t\t\t<td>{instr}</td>\n")
    f.write(f"\t\t\t<td>{solr.cost:.4f}</td>\n")
    f.write(f"\t\t\t<td>{timer:.4f}</td>\n")
    f.write(f"\t\t\t<td>{len(solr.tour)}</td>\n")


def write_row_middle(f, solr, timer):
    f.write(f"\t\t\t<td>{solr.cost:.4f}</td>\n")
    f.write(f"\t\t\t<td>{timer:.4f}</td>\n")
    f.write(f"\t\t\t<td>{len(solr.tour)}</td>\n")


def write_row_end(f, solr, timer):
    f.write(f"\t\t\t<td>{solr.cost:.4f}</td>\n")
    f.write(f"\t\t\t<td>{timer:.4f}</td>\n")
    f.write(f"\t\t\t<td>{len(solr.tour)}</td>\n")
    f.write("\t\t</tr>\n")


def write_tail(f):
    f.write("\t</tbody>\n")
    f.write("</table>\n")
    f.close()


def inst_name(instr):
    return f"{instr.split("/")[-1].split(".")[0]}"

seed = 0
random.seed(seed)
files = ["Instances/CMT/vrp/vrpnc1.txt", "Instances/CMT/vrp/vrpnc2.txt", "Instances/CMT/vrp/vrpnc3.txt",
         "Instances/CMT/vrp/vrpnc4.txt", "Instances/CMT/vrp/vrpnc5.txt", "Instances/CMT/vrp/vrpnc6.txt",
         "Instances/CMT/vrp/vrpnc7.txt", "Instances/CMT/vrp/vrpnc8.txt", "Instances/CMT/vrp/vrpnc9.txt",
         "Instances/CMT/vrp/vrpnc10.txt", "Instances/CMT/vrp/vrpnc11.txt", "Instances/CMT/vrp/vrpnc12.txt",
         "Instances/CMT/vrp/vrpnc13.txt", "Instances/CMT/vrp/vrpnc14.txt"]
inst1 = Instance.create_array(files[0])  # añadido para que no de error
instances = [Instance.create_array(inst) for inst in files]

fd = write_head(["random_greedy_50", "push_forward_insertion", "grasp_full_50_0.8", "grasp_pfi_50_0.8"])

ar2 = [instances[0], instances[1], instances[5], instances[6]]
posar = [0, 1, 5, 6]
for i in range(len(ar2)):

    t = time.perf_counter()
    sol = Sol(ar2[i])
    SolInitializer.generate_best_random_greedy_sol_out_of(50, sol)
    write_row_start(fd, inst_name(files[posar[i]]), sol, time.perf_counter() - t)
    print(f"{files[posar[i]]} - Random Greedy 50")
    print(f"{sol.cost:.4f} - {time.perf_counter() - t:.4f} - {len(sol.tour)}")

    t = time.perf_counter()
    sol = Sol(ar2[i])
    SolInitializer.generate_push_forward_insertion(sol)
    write_row_middle(fd, sol, time.perf_counter() - t)
    print(f"{files[posar[i]]} - Push Forward Insertion")
    print(f"{sol.cost:.4f} - {time.perf_counter() - t:.4f} - {len(sol.tour)}")

    t = time.perf_counter()
    sol = Sol(ar2[i])
    SolInitializer.best_grasp_full_out_of(50, sol, 0.8)
    write_row_middle(fd, sol, time.perf_counter() - t)
    print(f"{files[posar[i]]} - GRASP 50 0.8")
    print(f"{sol.cost:.4f} - {time.perf_counter() - t:.4f} - {len(sol.tour)}")

    t = time.perf_counter()
    sol = Sol(ar2[i])
    SolInitializer.best_grasp_pfi_out_of(50, sol, 0.8)
    write_row_end(fd, sol, time.perf_counter() - t)
    print(f"{files[posar[i]]} - GRASP PFI 50 0.8")
    print(f"{sol.cost:.4f} - {time.perf_counter() - t:.4f} - {len(sol.tour)}")

write_tail(fd)
