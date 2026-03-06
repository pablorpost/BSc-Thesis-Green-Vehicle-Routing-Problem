import copy


class Sol:
    def __init__(self, instance):
        self.instance = copy.copy(instance)
        self.tour = []
        self.cost = float('inf')

        self.weight_of_vehicle = 0  # invent
        fuel_consumption_rate_fully_loaded = 2  # 1 * (self.weight_of_vehicle + self.instance.q)  # invent
        self.fuel_consumption_rate_empty = 1  # 1 * self.weight_of_vehicle  # invent
        capacity_of_vehicle = self.instance.q
        self.alfa = (fuel_consumption_rate_fully_loaded - self.fuel_consumption_rate_empty) / capacity_of_vehicle
        coefficient_of_vehicle_fuel_consumption = 0  # invent
        self.b = coefficient_of_vehicle_fuel_consumption

    def __copy__(self):
        sol = Sol(self.instance)
        sol.tour = [route[:] for route in self.tour]
        sol.cost = self.cost
        return sol

    def is_initialised(self):
        return len(set([node for route in self.tour for node in route])) == self.instance.n

    def cost_by_weight(self, weight, distance):
        return (self.alfa * weight + self.fuel_consumption_rate_empty) * distance

    def evaluate_list(self, tour):
        cost = 0
        for route in tour:
            distances = [self.instance.weight_edge(0, route[0])]
            loads = [self.instance.deliver[route[0]], self.instance.pickup[route[0]]]
            for node_pos in range(1, len(route)):
                distances.append(self.instance.weight_edge(route[node_pos - 1], route[node_pos]))
                loads.append(self.instance.pickup[route[node_pos]] + loads[-1])
                for i in range(node_pos+1):
                    loads[i] += self.instance.deliver[route[node_pos]]
            distances.append(self.instance.weight_edge(route[-1], 0))
            for i in range(len(distances)):
                cost += self.cost_by_weight(loads[i], distances[i])
        return cost

    def evaluate_route_list(self, route):
        cost = 0
        distances = [self.instance.weight_edge(0, route[0])]
        loads = [self.instance.deliver[route[0]], self.instance.pickup[route[0]]]
        for node_pos in range(1, len(route)):
            distances.append(self.instance.weight_edge(route[node_pos - 1], route[node_pos]))
            loads.append(self.instance.pickup[route[node_pos]] + loads[-1])
            for i in range(node_pos + 1):
                loads[i] += self.instance.deliver[route[node_pos]]
        distances.append(self.instance.weight_edge(route[-1], 0))
        for i in range(len(distances)):
            cost += self.cost_by_weight(loads[i], distances[i])
        return cost

    def feasible_route(self, route):
        can_pick = can_deliver = self.instance.q
        for node in self.tour[route]:
            if can_deliver - self.instance.q + can_pick - self.instance.deliver[node] < 0:
                return False
            can_deliver -= self.instance.deliver[node]
            if can_pick - self.instance.pickup[node] < 0:
                return False
            can_pick -= self.instance.pickup[node]
        return True

    def feasible_route_list(self, route):
        can_pick = can_deliver = self.instance.q
        for node in route:
            if can_deliver - self.instance.q + can_pick - self.instance.deliver[node] < 0:
                return False
            can_deliver -= self.instance.deliver[node]
            if can_pick - self.instance.pickup[node] < 0:
                return False
            can_pick -= self.instance.pickup[node]
        return True

    def cost_of_node(self, node):
        cost = 0
        cost += self.instance.weight_edge(0, node) * self.instance.deliver[node]
        cost += self.instance.weight_edge(node, 0) * self.instance.pickup[node]
        return cost

    def cost_of_node_route(self, node_pos, route):
        if len(self.tour[route]) == 1:
            return self.cost_of_node(self.tour[route][0])
        cost = self.evaluate_route_list(self.tour[route])
        node = self.tour[route].pop(node_pos)
        cost -= self.evaluate_route_list(self.tour[route])
        self.tour[route].insert(node_pos, node)
        return cost

    def swap_r1p1_r2p2(self, r1, p1, r2, p2):
        if r1 == r2:
            return self.exchange_r1p1_r1p2(r1, p1, p2)
        c1 = self.tour[r1].pop(p1)
        c2 = self.tour[r2].pop(p2)
        self.tour[r1].insert(p1, c2)
        self.tour[r2].insert(p2, c1)
        if self.feasible_route(r1) and self.feasible_route(r2):
            return True
        self.tour[r1].pop(p1)
        self.tour[r2].pop(p2)
        self.tour[r1].insert(p1, c1)
        self.tour[r2].insert(p2, c2)
        return False

    def exchange_r1p1_r1p2(self, r1, p1, p2):
        if p1 == p2:
            return True
        c1 = self.tour[r1].pop(p1)
        c2 = self.tour[r1].pop(p2 - 1 if p1 < p2 else p2)
        self.tour[r1].insert(p1 if p1 < p2 else p1 - 1, c2)
        self.tour[r1].insert(p2, c1)
        if self.feasible_route(r1):
            return True
        self.tour[r1].pop(p1)
        self.tour[r1].pop(p2 - 1 if p1 < p2 else p2)
        self.tour[r1].insert(p1 if p1 < p2 else p1 - 1, c1)
        self.tour[r1].insert(p2, c2)
        return False

    def move_r1p1_r2p2(self, r1, p1, r2, p2):
        if r2 == r1:
            return self.move_r1p1_r1p2(r1, p1, p2)
        if r2 == len(self.tour) and p2 == 0:
            if len(self.tour[r1]) == 1:
                return False
            self.tour.append([])
        elif r2 == len(self.tour):
            return False
        c = self.tour[r1].pop(p1)
        self.tour[r2].insert(p2, c)
        if self.feasible_route(r2):
            if not self.tour[r1]:
                self.tour.pop(r1)
            return True
        self.tour[r2].pop(p2)
        self.tour[r1].insert(p1, c)
        if not self.tour[r2]:
            self.tour.pop(r2)
        return False

    def move_r1p1_r1p2(self, r1, p1, p2):
        if p1 == p2:
            return True
        c = self.tour[r1].pop(p1)
        self.tour[r1].insert(p2, c)
        if self.feasible_route(r1):
            return True
        self.tour[r1].pop(p2)
        self.tour[r1].insert(p1, c)
        return False

    def first_improvement_swap(self):
        cost = self.evaluate_list(self.tour)
        for i in range(len(self.tour)):
            for j in range(len(self.tour[i])):
                for k in range(i, len(self.tour)):
                    for m in range(len(self.tour[k])):
                        done = self.swap_r1p1_r2p2(i, j, k, m)
                        if done:
                            if self.evaluate_list(self.tour) < cost:
                                self.first_improvement_swap()
                                self.cost = self.evaluate_list(self.tour)
                                return True
                            self.swap_r1p1_r2p2(i, j, k, m)
        return False

    def best_improvement_swap(self):
        cost = self.evaluate_list(self.tour)
        best_change = None
        for i in range(len(self.tour)):
            for j in range(len(self.tour[i])):
                for k in range(i, len(self.tour)):
                    for m in range(len(self.tour[k])):
                        done = self.swap_r1p1_r2p2(i, j, k, m)
                        if done:
                            if self.evaluate_list(self.tour) < cost:
                                cost = self.evaluate_list(self.tour)
                                best_change = (i, j, k, m)
                            self.swap_r1p1_r2p2(i, j, k, m)
        if best_change is not None:
            self.swap_r1p1_r2p2(best_change[0], best_change[1], best_change[2], best_change[3])
            self.best_improvement_swap()
            self.cost = self.evaluate_list(self.tour)
            return True
        return False

    def first_improvement_move(self):
        cost = self.evaluate_list(self.tour)
        for i in range(len(self.tour)):
            for j in range(len(self.tour[i])):
                for k in range(len(self.tour)):
                    for m in range(len(self.tour[k])):
                        back = [sublist[:] for sublist in self.tour]
                        done = self.move_r1p1_r2p2(i, j, k, m)
                        if done:
                            if self.evaluate_list(self.tour) < cost:
                                self.first_improvement_move()
                                self.cost = self.evaluate_list(self.tour)
                                return True
                            self.tour = back
                k, m = len(self.tour), 0
                back = [sublist[:] for sublist in self.tour]
                done = self.move_r1p1_r2p2(i, j, k, m)
                if done:
                    if self.evaluate_list(self.tour) < cost:
                        self.first_improvement_move()
                        self.cost = self.evaluate_list(self.tour)
                        return True
                    self.tour = back
        return False

    def best_improvement_move(self):
        cost = self.evaluate_list(self.tour)
        best_change = None
        for i in range(len(self.tour)):
            for j in range(len(self.tour[i])):
                for k in range(len(self.tour)):
                    for m in range(len(self.tour[k])):
                        back = [sublist[:] for sublist in self.tour]
                        done = self.move_r1p1_r2p2(i, j, k, m)
                        if done:
                            if self.evaluate_list(self.tour) < cost:
                                cost = self.evaluate_list(self.tour)
                                best_change = (i, j, k, m)
                            self.tour = back
                k, m = len(self.tour), 0
                back = [sublist[:] for sublist in self.tour]
                done = self.move_r1p1_r2p2(i, j, k, m)
                if done:
                    if self.evaluate_list(self.tour) < cost:
                        cost = self.evaluate_list(self.tour)
                        best_change = (i, j, k, m)
                    self.tour = back
        if best_change is not None:
            self.move_r1p1_r2p2(best_change[0], best_change[1], best_change[2], best_change[3])
            self.best_improvement_move()
            self.cost = self.evaluate_list(self.tour)
            return True
        return False

    def first_improvement_2_opt(self):
        for route in range(len(self.tour)):
            cost = self.evaluate_route_list(self.tour[route])
            for i in range(len(self.tour[route])):
                for j in range(i + 1, len(self.tour[route])):
                    self.tour[route][i:j] = self.tour[route][i:j][::-1]
                    if self.feasible_route(route):
                        if self.evaluate_route_list(self.tour[route]) < cost:
                            self.first_improvement_2_opt()
                            self.cost = self.evaluate_list(self.tour)
                            return True
                    self.tour[route][i:j] = self.tour[route][i:j][::-1]
        return False

    def best_move_swap(self):
        dm, ds = False, False
        while not dm or not ds:
            if not dm:
                if self.best_improvement_move():
                    ds = False
                dm = True
            if not ds:
                if self.best_improvement_swap():
                    dm = False
                ds = True

    def vnd(self):
        imp = True
        while imp:
            imp = self.best_improvement_move() or self.best_improvement_swap() or self.first_improvement_2_opt()
