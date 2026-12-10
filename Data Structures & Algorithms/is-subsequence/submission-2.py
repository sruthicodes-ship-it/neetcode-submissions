class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:

        if len(t) < len(s):
            return False

        jnext = 0

        for i in range(len(s)):
            found = False

            for j in range(jnext, len(t)):
                if s[i] == t[j]:
                    print("Jnext value is:", jnext)
                    jnext = j + 1
                    found = True
                    break

            if not found:
                return False

        return True