
def find(idx, parents):
    if parents[idx][0] != idx:
        return find(parents[idx][0], parents)
    return idx


def union(idx1, idx2, parents):
    representant1 = find(idx1, parents)
    representant2 = find(idx2, parents)
    
    if representant1 == representant2:
        return

    set1 = parents[representant1][1]
    set2 = parents[representant2][1]
    inter = set1.intersection(set2)

    if len(inter) > 0:
        parents[representant2][0] = representant1
        parents[representant1][1] = set1.union(set2)



class Solution:
    def accountsMerge(self, accounts: list[list[str]]) -> list[list[str]]:
        # 1. define needed structers
            # parents[i][0] = list which represents parent of account
            # parents[i][1] = set of emails
            # sort accounts by name

        # 2. union find
            # find(idx, parents) - if parents[idx] != idx then idx = parents[i] -> find(idx, parents)
            # union(representant1, representant2)
                # if email present in two of these sets then union parents[rep2][0] = rep1
                # merge two sets when union and parents[rep1][1] = set1.merge(set2)

        # 3. return answer
            # seen = set()
            # result = []
            # loop through parents
                # find representant
                # cast set to list and sort
                # create list with ["name"].extend(sorted_list with emails)
                # append to result
                # add representant to seen
            # retrun result

        n = len(accounts)
        accounts.sort()
        parents = [[i, set(accounts[i][1::])] for i in range(n)]
        buckets = [0]
        cur_name = accounts[0][0]
        for i in range(n):
            if cur_name != accounts[i][0]:
                buckets.append(i)
                cur_name = accounts[i][0]
        
        buckets.append(n)
        b = len(buckets)

        for j in range(b - 1):
            start, end = buckets[j], buckets[j+1]
            for k in range(start, end - 1):
                for l in range(k + 1, end):
                    union(k, l, parents)


        seen = set()
        result = []
        for i in range(n):
            rep = find(i, parents)
            if rep not in seen:
                merged = sorted(list(parents[rep][1]))
                sub_res = [accounts[rep][0]]
                sub_res.extend(merged)
                print(merged, sub_res)
                result.append(sub_res)
                seen.add(rep)

        return result




