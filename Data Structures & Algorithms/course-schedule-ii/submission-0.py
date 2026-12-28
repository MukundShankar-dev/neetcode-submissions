class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        courses = {}
        for prereq in prerequisites:
            if prereq[0] not in courses:
                courses[prereq[0]] = []
            courses[prereq[0]].append(prereq[1])

        visiting = set()
        completed = set()

        def helper(c, order):
            if c in visiting:
                return []
            if c in completed:
                return order
            
            else:
                visiting.add(c)
                for prereq in courses.get(c, []):
                    if not helper(prereq, order):
                        return []
                visiting.remove(c)
                completed.add(c)
                order.append(c)
            return order
        
        order = []
        for i in range(numCourses):
            if not helper(i, order):
                return []
        return order