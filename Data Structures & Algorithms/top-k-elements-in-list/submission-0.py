class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq ={}

        for i,n in enumerate(nums):
             freq[n] = freq.get(n,0)+1

        ordered = sorted(freq,key=freq.get,reverse=True)
        return ordered[:k]

        
        