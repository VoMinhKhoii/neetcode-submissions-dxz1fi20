class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        seen = defaultdict(list)
        alphabet_counts = 26 * [0]

        for i in strs:
            for j in i:
                alphabet_counts[ord(j) - ord('a')] += 1
            seen[tuple(alphabet_counts)].append(i)
            alphabet_counts = 26 * [0]
        return list(seen.values())