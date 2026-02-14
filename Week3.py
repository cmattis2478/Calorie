import json
import networkx as nx

g=nx.Graph()
file_path="imdb_movies_2000to2022.prolific.json"

with open(file_path, 'r') as in_file:
    for line in in_file:
        this_movie = json.loads(line)
        for actor_id, actor_name in this_movie['actors']:
            g.add_node(actor_id, name=actor_name)

        i=0
        for left_actor_id, left_Actor_name in this_movie['actors']:
            for right_actor_id, right_actor_name in this_movie['actors'][i+1:]: #left to right actors to see connections
                current_weight = g[left_actor_id][right_actor_id]['weight'] if g.has_edge(left_actor_id, right_actor_id) else 0
                g.add_edge(left_actor_id, right_actor_id, weight=current_weight + 1)
            i+=1
print("Nodes:", len(g.nodes))
print("Edges:", len(g.edges))

nx.write_graphml(g, "actors.graphml")
print("Graph saved as actors.graphml")

top_K = 20
deg_list= sorted(g.degree, key=lambda x: x[1], reverse=True) #sort the degree of the nodes in descending order
print("\n Top 20 actors by number of neighbors:")
for node_id, deg in deg_list:
    print(f"{g.nodes[node_id].get('name', node_id)} - {deg}")