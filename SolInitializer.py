import copy
import random
import Utils
from concurrent.futures import ThreadPoolExecutor


def generate_best_random_greedy_sol_out_of(n, sol):
    for _ in range(n):
        tour = [[]]
        route = 0
        can_pick = can_deliver = sol.instance.q
        size = sol.instance.n
        to_visit = list(range(1, size + 1))

        while to_visit:
            i = 0
            random_pos = random.randint(0, size - 1)
            while (can_deliver - sol.instance.q + can_pick - sol.instance.deliver[to_visit[random_pos]] < 0) or (can_pick - sol.instance.pickup[to_visit[random_pos]] < 0):
                random_pos += 1
                if random_pos == size:
                    random_pos = 0
                i += 1
                if i >= size:
                    i = 0
                    can_pick = can_deliver = sol.instance.q
                    route += 1
                    tour.append([])
            size -= 1
            node = to_visit.pop(random_pos)
            tour[route].append(node)
            can_pick -= sol.instance.pickup[node]
            can_deliver -= sol.instance.deliver[node]
        s1 = copy.copy(sol)
        s1.tour = copy.deepcopy(tour)
        s1.first_improvement_swap()
        if s1.cost < sol.cost:
            sol.tour = copy.deepcopy(s1.tour)
            sol.cost = s1.cost
    sol.best_improvement_move()


def generate_best_random_sol_out_of(n, sol):
    for _ in range(n):
        tour = [[]]
        route = 0
        can_pick = can_deliver = sol.instance.q
        to_visit = list(range(1, sol.instance.n + 1))
        random.shuffle(to_visit)
        while to_visit:
            node = to_visit.pop()
            if (can_deliver - sol.instance.q + can_pick - sol.instance.deliver[node] < 0) or (can_pick - sol.instance.pickup[node] < 0):
                route += 1
                tour.append([])
                can_pick = can_deliver = sol.instance.q
            tour[route].append(node)
            can_pick -= sol.instance.pickup[node]
            can_deliver -= sol.instance.deliver[node]
        cost = sol.evaluate_list(tour)
        if cost < sol.cost:
            sol.cost = cost
            sol.tour = copy.deepcopy(tour)


def generate_push_forward_insertion(sol):
    route = -1
    to_visit = list(range(1, sol.instance.n + 1))
    to_visit.sort(key=lambda x: sol.cost_of_node(x))
    while to_visit:
        route += 1
        sol.tour.append([])
        sol.tour[route].append(to_visit.pop())
        found = True
        prev = sol.cost_of_node(sol.tour[route][0])
        while found:
            best_node = None
            best_cost = float('inf')
            best_pos = None
            for node in to_visit:
                for i in range(len(sol.tour[route]) + 1):
                    sol.tour[route].insert(i, node)
                    if sol.feasible_route(route):
                        new_cost = sol.evaluate_route_list(sol.tour[route])
                        if new_cost < best_cost:
                            best_cost = new_cost
                            best_node = node
                            best_pos = i
                    sol.tour[route].pop(i)
            if best_node is not None:
                cost_of_adition = best_cost - prev
                if cost_of_adition > sol.cost_of_node(to_visit[-1]):
                    found = False
                else:
                    sol.tour[route].insert(best_pos, best_node)
                    to_visit.remove(best_node)
                    prev = best_cost
            else:
                found = False
    sol.cost = sol.evaluate_list(sol.tour)
    sol.vnd()
    """s1 = copy.copy(sol)
    s2 = copy.copy(sol)
    s1.first_improvement_swap()
    s2.best_improvement_swap()
    if s1.cost < s2.cost and s1.cost < sol.cost:
        sol.tour = copy.deepcopy(s1.tour)
        sol.cost = s1.cost
    elif s2.cost < sol.cost:
        sol.tour = copy.deepcopy(s2.tour)
        sol.cost = s2.cost
    sol.best_improvement_move()"""


def best_grasp_pfi_out_of(n, sol, alpha):
    for _ in range(n):
        tour = [[]]
        route = 0
        candidates = (list(range(1, sol.instance.n + 1)))
        candidates.sort(key=lambda x: sol.cost_of_node(x))
        tour[0].append(candidates.pop())

        while candidates:
            gmin = float('inf')
            gmax = 0
            g = []

            insertion = {}
            for i in candidates:
                best_pos = None
                best_cost = float('inf')
                for j in range(len(tour[route])):
                    tour[route].insert(j, i)
                    if sol.feasible_route_list(tour[route]):
                        new_cost = sol.evaluate_route_list(tour[route])
                        if new_cost < best_cost:
                            best_cost = new_cost
                            best_pos = j
                    tour[route].pop(j)
                if candidates[-1] == i and sol.cost_of_node(i) < best_cost:
                    insertion[i] = (True, 0)
                    best_cost = sol.cost_of_node(i)
                    if best_cost < gmin:
                        gmin = best_cost
                    if best_cost > gmax:
                        gmax = best_cost
                    g.append((best_cost, i))
                elif best_pos is not None:
                    insertion[i] = (False, best_pos)
                    if best_cost < gmin:
                        gmin = best_cost
                    if best_cost > gmax:
                        gmax = best_cost
                    g.append((best_cost, i))

            mu = gmin + alpha * (gmax - gmin)
            g.sort(key=lambda x: x[0])
            ind = Utils.bin_limits(g, mu)
            rcl = [i[1] for i in g[:ind]]
            node = rcl[random.randint(0, ind - 1)]
            if insertion[node][0]:
                route += 1
                tour.append([node])
            else:
                tour[route].insert(insertion[node][1], node)
            candidates.remove(node)

        s1 = copy.copy(sol)
        s1.tour = copy.deepcopy(tour)
        s1.first_improvement_swap()
        if s1.cost < sol.cost:
            sol.tour = copy.deepcopy(s1.tour)
            sol.cost = s1.cost
    sol.best_improvement_move()


"""
def best_grasp_full_out_of(n, sol, alpha):
    for _ in range(n):
        tour = [[]]
        n_routes = 1
        candidates = list(range(1, sol.instance.n + 1))
        tour[0].append(candidates.pop(random.randint(0, len(candidates) - 1)))
        while candidates:
            gmin = float('inf')
            gmax = 0
            g = []

            insertion = {}
            for i in candidates:
                best_pos = None
                best_route = None
                best_cost = float('inf')
                for route in range(n_routes):
                    for j in range(len(tour[route])):
                        tour[route].insert(j, i)
                        if sol.feasible_route_list(tour[route]):
                            new_cost = sol.evaluate_route(tour[route])
                            if new_cost < best_cost:
                                best_cost = new_cost
                                best_pos = j
                                best_route = route
                        tour[route].pop(j)
                if best_route is not None:
                    cost_new = sol.cost_of_node(i) + sol.evaluate_route(tour[best_route])
                else:
                    cost_new = sol.cost_of_node(i)
                if best_cost > cost_new:
                    best_route = n_routes
                    best_pos = 0
                    best_cost = cost_new
                insertion[i] = (best_route, best_pos)
                if best_cost < gmin:
                    gmin = best_cost
                if best_cost > gmax:
                    gmax = best_cost
                g.append((best_cost, i))

            if g:
                mu = gmin + alpha * (gmax - gmin)
                g.sort(key=lambda x: x[0])
                ind = Utils.bin_limits(g, mu)
                rcl = [i[1] for i in g[:ind]]
                if rcl:
                    node = rcl[random.randint(0, ind - 1)]
                    if insertion[node][0] == n_routes:
                        tour.append([node])
                        n_routes += 1
                    else:
                        tour[insertion[node][0]].insert(insertion[node][1], node)
                    candidates.remove(node)

        s1 = copy.copy(sol)
        s2 = copy.copy(sol)
        s1.tour = copy.deepcopy(tour)
        s2.tour = copy.deepcopy(tour)
        s1.first_improvement_swap()
        s2.best_improvement_swap()
        if s1.cost < s2.cost and s1.cost < sol.cost:
            sol.tour = copy.deepcopy(s1.tour)
            sol.cost = s1.cost
        elif s2.cost < sol.cost:
            sol.tour = copy.deepcopy(s2.tour)
            sol.cost = s2.cost
"""


def grasp_full(sol, alpha):
    tour = [[]]
    n_routes = 1
    candidates = list(range(1, sol.instance.n + 1))
    tour[0].append(candidates.pop(random.randint(0, len(candidates) - 1)))
    while candidates:
        gmin = float('inf')
        gmax = 0
        g = []

        insertion = {}
        for i in candidates:
            best_pos = None
            best_route = None
            best_cost = float('inf')
            for route in range(n_routes):
                for j in range(len(tour[route])):
                    tour[route].insert(j, i)
                    if sol.feasible_route_list(tour[route]):
                        new_cost = sol.evaluate_route_list(tour[route])
                        if new_cost < best_cost:
                            best_cost = new_cost
                            best_pos = j
                            best_route = route
                    tour[route].pop(j)
            if best_route is not None:
                cost_new = sol.cost_of_node(i) + sol.evaluate_route_list(tour[best_route])
            else:
                cost_new = sol.cost_of_node(i)
            if best_cost > cost_new:
                best_route = n_routes
                best_pos = 0
                best_cost = cost_new
            insertion[i] = (best_route, best_pos)
            if best_cost < gmin:
                gmin = best_cost
            if best_cost > gmax:
                gmax = best_cost
            g.append((best_cost, i))

        if g:
            mu = gmin + alpha * (gmax - gmin)
            g.sort(key=lambda x: x[0])
            ind = Utils.bin_limits(g, mu)
            rcl = [i[1] for i in g[:ind]]
            if rcl:
                node = rcl[random.randint(0, ind - 1)]
                if insertion[node][0] == n_routes:
                    tour.append([node])
                    n_routes += 1
                else:
                    tour[insertion[node][0]].insert(insertion[node][1], node)
                candidates.remove(node)
    s1 = copy.copy(sol)
    s1.tour = copy.deepcopy(tour)
    s1.first_improvement_swap()
    return s1.tour, s1.cost


def best_grasp_full_out_of(n, sol, alpha):
    with ThreadPoolExecutor(max_workers=6) as executor:
        results = list(executor.map(grasp_full, [copy.copy(sol) for _ in range(n)], [alpha]*n))
    results.sort(key=lambda x: x[1])
    sol.tour = results[0][0]
    sol.cost = results[0][1]
    sol.best_improvement_move()
