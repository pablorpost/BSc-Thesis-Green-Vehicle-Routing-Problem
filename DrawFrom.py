import Draw
import Instance
import Sol


filename = "Instances/CMT/vrp/vrpnc1.txt"
instance = Instance.create_array(filename)
sol = Sol.Sol(instance)
sol.tour = [[12, 37, 15, 45, 33, 39, 10, 49, 5], [46, 11, 16, 50, 21, 34, 30, 9, 38], [17, 44, 42, 19, 40, 41, 13, 25, 14], [47, 4, 18], [32, 2, 29, 20, 35, 36, 3, 28, 31, 22, 1], [27, 48, 8, 26, 7, 43, 24, 23, 6]]
sol.cost = sol.evaluate_list(sol.tour)

print([sol.feasible_route(i) for i in range(len(sol.tour))])

Draw.draw_graph(filename, instance, sol.tour, sol.cost)
for j in range(len(sol.tour)):
    Draw.draw_graph(filename, instance, sol.tour, sol.evaluate_route_list(sol.tour[j]), j)
