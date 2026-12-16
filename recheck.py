def hamiltonian(G, mode):
    if mode == "cycle":
        path = [0]
        visited = {0}
        return _extend(G, path, visited, mode)
    if mode == "path":
        for node in G:
            path = [node]
            visited = {node}
            result = _extend(G, path, visited, mode)
            if result is not None:
                return result
        return None
    else:
        raise ValueError("Must be path or cycle")
    
def _extend(G, path, visited, mode):
    if len(path) == len(G):
        if mode == "path":
            return path.copy()
        if mode == "cycle" and G.has_edge(path[0], path[-1]):
            return path.copy()
        return None
    neighbors = list(G.neighbors(path[-1]))
    for neighbor in neighbors:
        if neighbor not in visited:
            path.append(neighbor)
            visited.add(neighbor)
            save = _extend(G, path, visited, mode)
            if save is not None:
                return save
            path.pop(-1)
            visited.remove(neighbor)
            
def _quick_no(G, mode):
    return None