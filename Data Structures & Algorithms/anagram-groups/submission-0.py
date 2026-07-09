class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        seen = {}
        for current_name in strs:
            nametag = "".join(sorted(current_name))
            if nametag not in seen:
                seen[nametag] = [current_name]
            else:
                seen[nametag].append(current_name)
        return list(seen.values())