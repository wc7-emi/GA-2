import argparse
import gzip
from statistics import mean

from closeness import calculate_all_closeness
from graph import Graph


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
        description="Calculate serial closeness centrality for an edge-list dataset."
    )
    parser.add_argument("dataset", help="Path to the .txt or .txt.gz edge-list file")
    parser.add_argument(
        "output",
        nargs="?",
        default="output.txt",
        help="Path to the output results file (default: output.txt)"
    )
    args = parser.parse_args()

    print(f"Loading graph from {args.dataset}...")
    graph = load_graph(args.dataset)
    print(f"Loaded {len(list(graph.keys()))} vertices.")

    results = calculate_all_closeness(graph)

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
    print(f"Results saved to {args.output}")


if __name__ == "__main__":
    main()
