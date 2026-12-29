class Solution:
    def mostVisitedPattern(self, username: List[str], timestamp: List[int], website: List[str]) -> List[str]:
        records = sorted(zip(timestamp,username,website))

        D = defaultdict(list)
        for _,name,web in records:
            D[name].append(web)
            
        for key in D:
            base = D[key]
            D[key] = set(list(combinations(base, 3)))

        flatten = []
        for key in D:
            base = D[key]
            for element in base:
                flatten.append(element)
        final_dict = Counter(flatten)
        # print(final_dict)
        
        max_val = max(final_dict.values())
        candidates = []
        for key in final_dict:
            if final_dict[key] == max_val:
                candidates.append(key)
                
        return list(min(candidates))