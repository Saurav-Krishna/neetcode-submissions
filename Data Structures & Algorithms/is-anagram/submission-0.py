class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        hmap_s = {}
        hmap_t = {}
        if len(s) == len(t):
            for i in range(len(s)):
                if s[i] not in hmap_s:
                    hmap_s[s[i]] = 1
                else:
                    hmap_s[s[i]] += 1

            for i in range(len(t)):
                if t[i] not in hmap_t:
                    hmap_t[t[i]] = 1
                else:
                    hmap_t[t[i]] += 1

            s_keys = set(hmap_s.keys())
            t_keys = set(hmap_t.keys())

            if s_keys == t_keys:
                for i in s_keys:
                    if hmap_s[i] != hmap_t[i]:
                        return False

                return True

            else:
                return False

        else:
            return False
