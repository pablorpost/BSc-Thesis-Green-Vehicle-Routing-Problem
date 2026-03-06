import copy
import SolInitializer
import random


def ig(sol, beta, delta, greedy_des=False, greedy_cons=False, constructor=2, constructor_n=20, constructor_alpha=0.8):
    initialize(sol, constructor, constructor_n, constructor_alpha)
    delta_a = 0
    aux = copy.deepcopy(sol)
    while delta_a < delta:
        aux.cost, aux.tour = sol.cost, [sublist[:] for sublist in sol.tour]
        destroyed = destruction(aux, beta, greedy_des)
        reconstruction(aux, destroyed, greedy_cons)
        improvement(aux)
        if aux.cost < sol.cost:
            sol.cost, sol.tour = aux.cost, [sublist[:] for sublist in aux.tour]
            delta_a = 0
        else:
            delta_a += 1
    return sol


def initialize(sol, constructor, constructor_n, constructor_alpha):
    if (constructor==0):
        SolInitializer.generate_best_random_greedy_sol_out_of(constructor_n, sol)
    elif (constructor==1):
        SolInitializer.generate_best_random_sol_out_of(constructor_n, sol)
    elif (constructor==2):
        SolInitializer.generate_push_forward_insertion(sol)
    elif (constructor==3):
        SolInitializer.best_grasp_pfi_out_of(constructor_n, sol, constructor_alpha)
    elif (constructor==4):
        SolInitializer.best_grasp_full_out_of(constructor_n, sol, constructor_alpha)
    else:
        raise "Non existent constructor"


def destruction(sol, beta, greedy=False):
    to_destroy = int(beta * sol.instance.n)
    if greedy:
        return greedy_destruction(sol, to_destroy)
    return random_destruction(sol, to_destroy)


def reconstruction(sol, destroyed, greedy=False):
    if greedy:
        return greedy_reconstruction(sol, destroyed)
    return random_reconstruction(sol, destroyed)


def improvement(sol):
    sol.vnd()


def random_destruction(sol, to_remove):
    removed = []
    for _ in range(to_remove):
        route = random.randint(0, len(sol.tour)-1)
        removed.append(sol.tour[route].pop(random.randint(0,len(sol.tour[route])-1)))
        if len(sol.tour[route]) == 0:
            sol.tour.pop(route)
    return removed


def greedy_destruction(sol, to_remove):
    removed = []
    value = []
    for route in range(len(sol.tour)):
        for node_pos in range(len(sol.tour[route])):
            value.append([sol.cost_of_node_route(node_pos, route), route, node_pos])
    for _ in range(to_remove):
        value.sort()
        cost, route, node_pos = value.pop()
        removed.append(sol.tour[route].pop(node_pos))
        value = [val for val in value if val[1] != route]
        if len(sol.tour[route]) == 0:
            sol.tour.pop(route)
            value = [[c, r-1, p] if r > route else [c, r, p] for [c, r, p] in value]
        else:
            for node_pos in range(len(sol.tour[route])):
                value.append([sol.cost_of_node_route(node_pos, route), route, node_pos])
    return removed


def random_reconstruction(sol, destroyed):
    for node in destroyed:
        inserted = False
        posible_insertions = []
        for route in range(len(sol.tour)):
            for node_pos in range(len(sol.tour[route])):
                posible_insertions.append([route, node_pos])
        while not inserted:
            route, pos = posible_insertions.pop(random.randint(0, len(posible_insertions)-1))
            sol.tour[route].insert(pos, node)
            if sol.feasible_route(route):
                inserted = True
            else:
                sol.tour[route].remove(node)
                if not posible_insertions:
                    sol.tour.append([node])
                    inserted = True
    sol.cost = sol.evaluate_list(sol.tour)


def greedy_reconstruction(sol, destroyed):
    for node in destroyed:
        best_cost = float('inf')
        best_route = None
        best_pos = None
        for route in range(len(sol.tour)):
            costr = sol.evaluate_route_list(sol.tour[route])
            for node_pos in range(len(sol.tour[route])+1):
                sol.tour[route].insert(node_pos, node)
                if sol.feasible_route(route):
                    cost = sol.evaluate_route_list(sol.tour[route]) - costr
                    if cost < best_cost:
                        best_cost = cost
                        best_route = route
                        best_pos = node_pos
                sol.tour[route].remove(node)
        if sol.cost_of_node(node) < best_cost:
            sol.tour.append([node])
            sol.cost += sol.cost_of_node(node)
        else:
            sol.tour[best_route].insert(best_pos, node)
            sol.cost += best_cost
