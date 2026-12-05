class Solution:
    def resultingString(self, s: str) -> str:
        arr=[]
        for ch in s:
            if arr and (abs(ord(arr[-1])-ord(ch))==1 or abs(ord(arr[-1])-ord(ch))==25):
                arr.pop()
            else:
                arr.append(ch)
        return "".join(arr)