
graph = {
    "Helpdesk": ["Admission Office", "IT Support"],
    "Admission Office": ["Helpdesk", "Registration Office"],
    "Registration Office": ["Admission Office", "Examination Office", "Finance Office"],
    "Examination Office": ["Registration Office"],
    "Finance Office": ["Registration Office"],
    "IT Support": ["Helpdesk"]
}

def bfs(start, goal):
    visited = [start]
    q = [[start]]
    while q:
        path = q.pop(0)
        node = path[-1]
        print("Visited:", node)
        if node == goal:
            return path
        for n in graph[node]:
            if n not in visited:
                visited.append(n)
                q.append(path + [n])
    return None

print("================================")
print("     CAMPUS HELPDESK ASSISTANT")
print("================================")
print("Available Services:")
print("1. Admission")
print("2. Registration")
print("3. Examination")
print("4. Fee Payment")
print("5. IT Support")
q = input("\nEnter your question: ")
q = q.lower()
q = q.replace("?", "")
q = q.replace(".", "")
q = q.replace(",", "")
words = q.split()
service = None
purpose = None
if "admission" in words or "apply" in words:
    service = "Admission Office"
    purpose = "Admission Information"
elif "registration" in words or "course" in words:
    service = "Registration Office"
    purpose = "Course Registration"
elif "exam" in words or "result" in words:
    service = "Examination Office"
    purpose = "Exam and Result Information"
elif "fee" in words or "payment" in words:
    service = "Finance Office"
    purpose = "Fee Payment"
elif "internet" in words or "computer" in words:
    service = "IT Support"
    purpose = "Computer and Internet Support"
if service is None:
    print("\nSorry, your question is not understood.")
    print("Please visit the Helpdesk.")
else:
    print("\n--------------------------------")
    print("QUERY RESULT")
    print("--------------------------------")
    print("Recognized Service:", service)
    print("Purpose:", purpose)
    print("\nFinding the shortest route...")
    route = bfs("Helpdesk", service)
    print("\n--------------------------------")
    print("ROUTE RESULT")
    print("--------------------------------")
    if route:
        print("Your route:", " -> ".join(route))
        print("Total Locations:", len(route))
        print("Total Steps:", len(route) - 1)
        print("\nPlease visit the", service)
    else:
        print("No route found.")
