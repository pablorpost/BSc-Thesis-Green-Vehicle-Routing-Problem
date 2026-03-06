import random
import time

import Draw
import Instance
import IteratedGreedy
import SolInitializer
from Sol import Sol
from datetime import datetime
import xlsxwriter


def inst_name(instr):
    return f"{instr.split("/")[-1].split(".")[0]}"


def write_row(sheet, r, c, cost, timer, rs, des, best=False):
    formatr = format2 if best else format1
    sheet.write(r, c, cost, formatr)
    sheet.write(r, c + 1, timer, formatr)
    sheet.write(r, c + 2, rs, formatr)
    sheet.write(r, c + 3, des, formatr)


seed = 0
random.seed(seed)
files = ["Instances/CMT/vrp/vrpnc1.txt", "Instances/CMT/vrp/vrpnc2.txt", "Instances/CMT/vrp/vrpnc3.txt",
         "Instances/CMT/vrp/vrpnc4.txt", "Instances/CMT/vrp/vrpnc5.txt", "Instances/CMT/vrp/vrpnc6.txt",
         "Instances/CMT/vrp/vrpnc7.txt", "Instances/CMT/vrp/vrpnc8.txt", "Instances/CMT/vrp/vrpnc9.txt",
         "Instances/CMT/vrp/vrpnc10.txt", "Instances/CMT/vrp/vrpnc11.txt", "Instances/CMT/vrp/vrpnc12.txt",
         "Instances/CMT/vrp/vrpnc13.txt", "Instances/CMT/vrp/vrpnc14.txt"]
inst1 = Instance.create_array(files[0])  # añadido para que no de error
instances = [Instance.create_array(inst) for inst in files]

functions = ["random_greedy_10_ig_0.25_20", "push_forward_insertion_ig_0.25_20", "grasp_full_10_0.8_ig_0.25_20", "grasp_pfi_10_0.8_ig_0.25_20"]
parts = ["cost", "time", "routes", "deviation"]

workbook = xlsxwriter.Workbook(f"Results/tables_{datetime.now().strftime("%d-%m-%Y_%H-%M-%S")}.xlsx")
worksheet = workbook.add_worksheet()
format1 = workbook.add_format({'bold': 1, 'border': 1, 'align': 'center', 'valign': 'vcenter'})
format1p = workbook.add_format({'bold': 1, 'border': 1, 'align': 'center', 'valign': 'vcenter', 'num_format': '0.00%'})
format2 = workbook.add_format({'bold': 1, 'border': 1, 'align': 'center', 'valign': 'vcenter', 'fg_color': 'green'})
format2p = workbook.add_format({'bold': 1, 'border': 1, 'align': 'center', 'valign': 'vcenter', 'fg_color': 'green', 'num_format': '0.00%'})
format3 = workbook.add_format({'bold': 1, 'border': 1, 'align': 'center', 'valign': 'vcenter', 'fg_color': 'yellow'})

row = 0
col = 1
for f in range(len(functions)):
    worksheet.merge_range(row, col, row, col + 3, functions[f], format1)
    for p in range(len(parts)):
        worksheet.write(row + 1, col + p, parts[p], format1)
    col += 4

row = 2
col = 0
ar2 = [instances[0], instances[1], instances[5], instances[6]]
posar = [0, 1, 5, 6]
bests = [0]*len(functions)
timest = [0]*len(functions)
percentageDeviation = [0]*len(functions)

for i in range(len(ar2)):
    worksheet.write(row, col, inst_name(files[posar[i]]), format1)
    costs = []
    times = []
    routes = []

    t = time.perf_counter()
    sol = Sol(ar2[i])
    SolInitializer.generate_best_random_greedy_sol_out_of(10, sol)
    sol = IteratedGreedy.ig(sol, 0.25, 20)
    costs.append(sol.cost)
    times.append(time.perf_counter() - t)
    routes.append(len(sol.tour))
    print(f"{files[posar[i]]} - Random Greedy 50")
    print(f"{sol.cost:.4f} - {time.perf_counter() - t:.4f} - {len(sol.tour)}")
    Draw.draw_graph(files[i], instances[i], sol.tour, sol.cost)
    for j in range(len(sol.tour)):
        Draw.draw_graph(files[i], instances[i], sol.tour, sol.evaluate_route_list(sol.tour[j]), j)

    t = time.perf_counter()
    sol = Sol(ar2[i])
    SolInitializer.generate_push_forward_insertion(sol)
    sol = IteratedGreedy.ig(sol, 0.25, 20)
    costs.append(sol.cost)
    times.append(time.perf_counter() - t)
    routes.append(len(sol.tour))
    print(f"{files[posar[i]]} - Push Forward Insertion")
    print(f"{sol.cost:.4f} - {time.perf_counter() - t:.4f} - {len(sol.tour)}")
    Draw.draw_graph(files[i], instances[i], sol.tour, sol.cost)
    for j in range(len(sol.tour)):
        Draw.draw_graph(files[i], instances[i], sol.tour, sol.evaluate_route_list(sol.tour[j]), j)

    t = time.perf_counter()
    sol = Sol(ar2[i])
    SolInitializer.best_grasp_full_out_of(10, sol, 0.8)
    sol = IteratedGreedy.ig(sol, 0.25, 20)
    costs.append(sol.cost)
    times.append(time.perf_counter() - t)
    routes.append(len(sol.tour))
    print(f"{files[posar[i]]} - GRASP 50 0.8")
    print(f"{sol.cost:.4f} - {time.perf_counter() - t:.4f} - {len(sol.tour)}")
    Draw.draw_graph(files[i], instances[i], sol.tour, sol.cost)
    for j in range(len(sol.tour)):
        Draw.draw_graph(files[i], instances[i], sol.tour, sol.evaluate_route_list(sol.tour[j]), j)

    t = time.perf_counter()
    sol = Sol(ar2[i])
    SolInitializer.best_grasp_pfi_out_of(10, sol, 0.8)
    sol = IteratedGreedy.ig(sol, 0.25, 20)
    costs.append(sol.cost)
    times.append(time.perf_counter() - t)
    routes.append(len(sol.tour))
    print(f"{files[posar[i]]} - GRASP PFI 50 0.8")
    print(f"{sol.cost:.4f} - {time.perf_counter() - t:.4f} - {len(sol.tour)}")
    Draw.draw_graph(files[i], instances[i], sol.tour, sol.cost)
    for j in range(len(sol.tour)):
        Draw.draw_graph(files[i], instances[i], sol.tour, sol.evaluate_route_list(sol.tour[j]), j)

    bestIndex = costs.index(min(costs))
    bests[bestIndex] += 1
    for f in range(len(functions)):
        percentageDeviation[f] += (abs(costs[bestIndex]-costs[f])/costs[bestIndex])
        write_row(worksheet, row, 1+len(functions)*f, costs[f], times[f], routes[f], float(abs(costs[bestIndex]-costs[f])), best=bestIndex == f)
    row += 1
    timest = [timest[i] + times[i] for i in range(len(times))]

worksheet.write(row, 0, "Bests", format3)
maxBests = max(bests)
col = 1
for f in range(len(functions)):
    formatw = format2 if bests[f] == maxBests else format1
    worksheet.merge_range(row, col, row, col + 3, bests[f], formatw)
    col += 4
row += 1
worksheet.write(row, 0, "Times", format3)
lestTimeIndex = timest.index(min(timest))
col = 1
for f in range(len(functions)):
    formatw = format2 if f == lestTimeIndex else format1
    worksheet.merge_range(row, col, row, col + 3, timest[f], formatw)
    col += 4
row += 1
percentageDeviation = [p/len(ar2) for p in percentageDeviation]
leastDeviationIndex = percentageDeviation.index(min(percentageDeviation))
worksheet.write(row, 0, "Av. Dev", format3)
col = 1
for f in range(len(functions)):
    formatw = format2p if f == leastDeviationIndex else format1p
    worksheet.merge_range(row, col, row, col + 3, percentageDeviation[f], formatw)
    col += 4

workbook.close()
