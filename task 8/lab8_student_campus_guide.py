services = {
    "Library": ["library", "books"],
    "Admission Office": ["admission"],
    "Registration Office": ["registration"],
    "Examination Office": ["exam", "examination"],
    "Fee Office": ["fee", "payment"]
}
graph = {
    "Helpdesk": ["Library", "Admission Office"],
    "Library": ["Helpdesk", "Registration Office"],
    "Admission Office": ["Helpdesk", "Registration Office"],
    "Registration Office": ["Library", "Admission Office",
                            "Examination Office", "Fee Office"],
    "Examination Office": ["Registration Office"],
    "Fee Office": ["Registration Office"]
}
def bfs(start, goal):
    visited = [start]
    queue = [[start]]
    while queue:
        path = queue.pop(0)
        current = path[-1]
        if current == goal:
            return path
        for place in graph[current]:
            if place not in visited:
                visited.append(place)
                queue.append(path + [place])

    return None
def find_service(query):
    query = query.lower()
    query = query.replace("?", "")
    query = query.replace("!", "")
    words = query.split()

    for service in services:
        for keyword in services[service]:
            if keyword in words:
                return service

    return None
print("Student Campus Guide")
query = input("Enter your query: ")
service = find_service(query)
if service:
    route = bfs("Helpdesk", service)
    print("\nService:", service)
    print("Route:", " -> ".join(route))
    print("Response: Please visit the", service,
          "for assistance.")

else:
    print("\nSorry! I could not understand your query.")
    print("Please try again with a campus service.")


