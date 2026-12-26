class Solution:

    def encode(self, strs: List[str]) -> str:
        finalString = ""
        for word in strs:
            finalString = finalString+"x#x" +word
        return finalString

    def decode(self, s: str) -> List[str]:
        bigList = s.split("x#x")
        bigList.remove("")
        return bigList