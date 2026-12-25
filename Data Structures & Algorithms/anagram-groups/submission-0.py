class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hasher = defaultdict(list)


        for word in strs:
            alpha = [0] * 26
            for c in word:
                alpha[ord(c)-97] +=1
            # print(alpha)
            hasher[tuple(alpha)].append(word)


        return list(hasher.values())