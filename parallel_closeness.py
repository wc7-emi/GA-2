from mpi4py import MPI
from closeness import calculate_closeness

def parallel_closeness(graph):
    comm = MPI.COMM_WORLD
    rank = comm.Get_rank()
    size = comm.Get_size()

    vertices = list(graph.keys())
    my_vertices = vertices[rank::size]

    local_closeness = {}
    for source in my_vertices:
        local_closeness[source] = calculate_closeness(graph, source)

    all_results = comm.gather(local_closeness, root=0)

    if rank == 0:
        closeness = {}
        for partial in all_results:
            closeness.update(partial)
        return closeness

    return None
