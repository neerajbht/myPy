class Anagram:

    def isAnagram(self, source: str, dest: str) -> bool:
        if len(source) != len(dest):
            return False
        # convert   consider all lowercase
        holder = [0] * 26

        for i in range(len(source)):
            holder[ord(source[i]) - ord("a")] += 1
            holder[ord(dest[i]) - ord("a")] -= 1

        for val in holder:
            if val != 0:
                return False
        return True
    
    def checkIsAnangram


a = Anagram()


print(a.isAnagram("test", "ttse"))
