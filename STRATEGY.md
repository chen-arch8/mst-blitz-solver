# Strategy

Read the entire input as bytes, split once, and convert the tokens to integers in bulk. Discard self-loops and pack each edge into one integer: weight in the high bits and two 16-bit vertex IDs below it. Sort these integers and run Kruskal's algorithm with union by size and path halving, stopping after n−1 accepted edges. If fewer edges can be accepted, the graph is disconnected. Python integers preserve the full weight sum.

Kruskal's cut property guarantees a minimum spanning tree; endpoint ordering merely breaks equal-weight ties. Packing and sorting 100,000 random edges took 0.067–0.084 seconds locally, compared with 0.090–0.098 seconds for tuples (six runs, including construction).

Local Python 3.13 wall times including process startup and file I/O, one run each: 50,000 vertices and 100,000 random sparse edges 0.221 s; 450 vertices and 100,000 dense edges 0.141 s; 50,000 vertices and 100,000 equal-weight edges 0.184 s; disconnected graph 0.234 s; parallel edges 0.196 s; 50,000-vertex path with near-maximum weights 0.116 s. These are local measurements, not grading-machine guarantees. The solver also matched an independent Prim implementation on 180 small randomized graphs.
