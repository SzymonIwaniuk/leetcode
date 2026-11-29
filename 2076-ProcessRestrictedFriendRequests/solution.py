class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
        # union find approach
        # what is representant of set?
            ## smallest labeled person
        # data structures
            ##  0    1 - persons
            ## [[set(restricted_friendships), representant], ...]
            ## on declare representant = person
        # functions
            ## find
                # look for representant of person till person != representant
            ## union
                ## given request
                ## find(request[0]) and find(request[1])
                ## smallest labeled person become new representant for both sets if not restricted
        # return result array

        # we have to look for all restrictions when union sets, 
        # so update restrictions sets for both representants

        # time complexity O(n^2)(iterate through all people * execution of find function)
        # space complexity O(n^2) (number of people * max restrictions)

        def find(x):
            rep = sets[x][1]
            if x != rep:
                return find(rep)

            return sets[rep]
            
        def union(x, y):
            rest_x, rep_x = find(x)
            rest_y, rep_y = find(y)
            # print(x, y, rep_x, rep_y, rest_x, rest_y)

            if any(find(i)[1] == rep_x for i in rest_y) or \
                any(find(j)[1] == rep_y for j in rest_x):
                # print("false")
                return False
            
            new_rest = rest_x.union(rest_y)
            new_rep = min(rep_x, rep_y)

            # print(new_rest, new_rep)
            sets[rep_x][0] = new_rest
            sets[rep_x][1] = new_rep
            sets[rep_y][0] = new_rest
            sets[rep_y][1] = new_rep

            return True

        sets = [[set(), i] for i in range(n)]
        for x, y in restrictions:
            sets[x][0].add(y)
            sets[y][0].add(x)

        result = []
        # i = 0
        for x, y in requests:
            # print(i)
            result.append(union(x, y))
            # i += 1

        # [3, 2] 11
        #  17 true
        return result
