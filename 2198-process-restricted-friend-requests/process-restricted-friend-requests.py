class Solution:
    def friendRequests(self, n, restrictions, requests):
        m, dict1, result = len(requests), {}, []

        def find(x):
            if x not in dict1:
                return x 
            else:
                if x != dict1[x]:
                    dict1[x] = find(dict1[x])
                return dict1[x]

        def union(x,y):
            a, b = find(x), find(y)

            if a != b:
                dict1[b] = a 

        for i in range(m):
            found_set, val = {find(requests[i][0]),find(requests[i][1])}, True

            for a,b in restrictions:
                if find(a) in found_set and find(b) in found_set:
                    val = False 
                    break 

            result.append(val)

            if val:
                union(requests[i][0],requests[i][1])

        return result 