class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        idk = {}
        for s in strs:
            count = [0]*26
            for alphabet in s:
                count[ord(alphabet)-ord("a")] +=1
            idk.setdefault(tuple(count), []).append(s)

        return list(idk.values())
        