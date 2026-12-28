class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        courses = {}
        for prereq in prerequisites:
            if prereq[0] not in courses:
                courses[prereq[0]] = []
            courses[prereq[0]].append(prereq[1])

        visiting = set()
        completed = set()

        def helper(c):
            if c in visiting:
                return False
            if c in completed:
                return True
            
            else:
                visiting.add(c)
                for prereq in courses.get(c, []):
                    if not helper(prereq):
                        return False
                visiting.remove(c)
                completed.add(c)
            return True
            
        for course in courses:
            if not helper(course):
                return False
        
        return True