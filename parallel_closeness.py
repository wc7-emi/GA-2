from mpi4py import MPI
from closeness import calculate_closeness
from tqdm import tqdm

def parallel_closeness(graph):
    comm = MPI.COMM_WORLD
    rank = comm.Get_rank()
    size = comm.Get_size()

    vertices = list(graph.keys())
    my_vertices = vertices[rank::size]
    rounds = max(
        len(vertices[current_rank::size])
        for current_rank in range(size)
    ) if vertices else 0

    local_closeness = {}
    progress = None
    if rank == 0:
        progress = tqdm(
            total=len(vertices),
            desc="Calculating parallel closeness",
            unit="vertex",
            bar_format="{desc}: {n_fmt}/{total_fmt} [{elapsed} elapsed, {rate_fmt}]"
        )

    for index in range(rounds):
        completed = 0

        if index < len(my_vertices):
            source = my_vertices[index]
            local_closeness[source] = calculate_closeness(graph, source)
            completed = 1

        completed_by_rank = comm.gather(completed, root=0)

        if rank == 0:
            progress.update(sum(completed_by_rank))

    if rank == 0:
        progress.close()

    all_results = comm.gather(local_closeness, root=0)

    if rank == 0:
        closeness = {}
        for partial in all_results:
            closeness.update(partial)
        return closeness

    return None
