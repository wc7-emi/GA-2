import argparse
import gzip
from statistics import mean
from time import perf_counter

from mpi4py import MPI

from graph import Graph
from parallel_closeness import parallel_closeness


def load_graph(filename):
    graph = Graph()
    opener = gzip.open if filename.endswith(".gz") else open

    with opener(filename, "rt") as file:
        for line in file:
            if not line.strip() or line.startswith("#"):
                continue

            values = line.split()
            if len(values) < 2:
                continue

            graph.add_edge(int(values[0]), int(values[1]))

    return graph


def main():
    parser = argparse.ArgumentParser(
        description="Calculate closeness centrality using MPI."
    )
    parser.add_argument("dataset", help="Path to the .txt or .txt.gz edge-list file")
    parser.add_argument(
        "output",
        nargs="?",
        default="output.txt",
        help="Path to the output results file (default: output.txt)"
    )
    args = parser.parse_args()

    comm = MPI.COMM_WORLD
    rank = comm.Get_rank()

    if rank == 0:
        print(f"Loading graph from {args.dataset}...")

    graph = load_graph(args.dataset)
    start = perf_counter()
    results = parallel_closeness(graph)
    elapsed = perf_counter() - start

    if rank == 0:
        with open(args.output, "w") as file:
            for vertex, score in results.items():
                file.write(f"{vertex} {score}\n")

        top_five = sorted(
            results.items(),
            key=lambda item: item[1],
            reverse=True
        )[:5]

        print("Top five nodes by closeness centrality:")
        for vertex, score in top_five:
            print(f"{vertex} {score}")

        print(f"Average closeness centrality: {mean(results.values())}")
        print(f"Centrality calculation time: {elapsed:.2f} seconds")
        print(f"Results saved to {args.output}")


if __name__ == "__main__":
    main()
