#import numpy as np


class InstanceCreator:

    def fill_graph(self, filename):
        raise NotImplementedError

    def weight_edge(self, u, v):
        raise NotImplementedError

    def __init__(self, filename):
        self.graph = []
        self.n = 0
        self.customers = []
        self.q = 0
        self.max_t = 0
        self.drop_t = 0
        self.fill_graph(filename)


class CompleteGraphArray(InstanceCreator):
    def fill_graph(self, filename):
        i = 0
        with open(filename, 'r') as f:
            self.n, self.q, max_t, drop_t = list(map(int, f.readline().split()))
            self.customers.append(list(map(int, f.readline().split())))
            while i < self.n:
                self.customers.append(list(map(int, f.readline().split())))
                i += 1

        for i in range(self.n+1):
            for j in range(i):
                self.graph.append(((self.customers[i][0] - self.customers[j][0]) ** 2 + (
                        self.customers[i][1] - self.customers[j][1]) ** 2)**(1/2))

    def weight_edge(self, u, v):
        if u == v:
            return 0
        (u, v) = (u, v) if u < v else (v, u)
        return self.graph[((v * (v - 1)) // 2) + u]


class CompleteGraphMatrix(InstanceCreator):
    def fill_graph(self, filename):
        i = 0
        with open(filename, 'r') as f:
            self.n, self.q, max_t, drop_t = list(map(int, f.readline().split()))
            self.customers.append(list(map(int, f.readline().split())))
            while i < self.n:
                self.customers.append(list(map(int, f.readline().split())))
                i += 1
        self.graph = [[0 for _ in range(self.n+1)]for _ in range(self.n+1)] #  np.zeros((self.n+1, self.n+1))
        for i in range(self.n+1):
            for j in range(i):
                self.graph[i][j] = self.graph[j][i] = (((self.customers[i][0] - self.customers[j][0]) ** 2 + (
                        self.customers[i][1] - self.customers[j][1]) ** 2)**(1/2))

    def weight_edge(self, u, v):
        return self.graph[u][v]


class Instance:
    def __init__(self, instance_creator):
        self.weight_edge = instance_creator.weight_edge
        self.n = instance_creator.n
        self.deliver = None
        self.pickup = None
        self.fill_load_and_type(instance_creator.customers)
        self.q = instance_creator.q
        self.max_t = instance_creator.max_t
        self.drop_t = instance_creator.drop_t
        self.graph = instance_creator.graph#np.array(instance_creator.graph)

    def __copy__(self):
        new = Instance.__new__(Instance)
        new.weight_edge = self.weight_edge
        new.n = self.n
        new.deliver = self.deliver.copy()
        new.pickup = self.pickup.copy()
        new.q = self.q
        new.max_t = self.max_t
        new.drop_t = self.drop_t
        new.graph = self.graph.copy()
        return new

    def fill_load_and_type(self, customers_creator):
        arr_deliver = [0]
        arr_pickup = [0]
        for customer in customers_creator[1:]:
            div1 = customer[0]/customer[1] if customer[1] != 0 else 2
            div2 = customer[1]/customer[0] if customer[0] != 0 else 2
            r = min(div1, div2)
            arr_deliver.append(r * customer[2])
            arr_pickup.append((1 - r) * customer[2])
        self.deliver = arr_deliver#np.array(arr_deliver)
        self.pickup = arr_pickup#np.array(arr_pickup)


def create_array(filename):
    return Instance(CompleteGraphArray(filename))


def create_matrix(filename):
    return Instance(CompleteGraphMatrix(filename))
