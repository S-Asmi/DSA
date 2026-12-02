class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        class dsu:
            def __init__(self,n):
                self.parent=[i for i in range(n)]
                self.size=[1 for _ in range(n)]

            def find(self,u):
                if self.parent[u]==u:
                    return u
                self.parent[u]=self.find(self.parent[u])
                return self.parent[u]

            def union(self,u,v):
                pu=self.find(u)
                pv=self.find(v)

                if pu==pv:
                    return False

                if self.size[pu]>=self.size[pv]:
                    self.size[pu]+=self.size[pv]
                    self.parent[pv]=pu
                else:
                    self.size[pv]+=self.size[pu]
                    self.parent[pu]=pv
                return True
        
        n=len(s)
        new=dsu(n)

        for u,v in pairs:
            new.union(u,v)
        
        par_child_map={}

        for i in range(n): # correction if needed
            par=new.find(i)
            if par not in par_child_map:
                par_child_map[par]=[i]
            else:
                par_child_map[par].append(i)
        

        ans=["" for _ in range(n)]
        for par in par_child_map:
            new_sort=[s[i] for i in par_child_map[par]]
            new_sort.sort()

            
            for j,i  in enumerate(par_child_map[par]):
                ans[i]=new_sort[j]
        
        return "".join(ans)









        
        


        