class ReverserString:
    def reverseString(self, s):
        # Convert the immutable string to a mutable list of characters
        ls = list(s)
        
        # Define the recursive helper function
        def helper(start, end, char_list):
            # Base case: when the pointers cross or meet
            if start >= end:
                return
            
            # Swap the characters
            char_list[start], char_list[end] = char_list[end], char_list[start]
            
            # Recursive step: call helper with updated pointers
            helper(start + 1, end - 1, char_list)
        
        # Call the helper function with the initial pointers
        helper(0, len(ls) - 1, ls)
        
        # Join the list back into a string and return it
        return "".join(ls)

# Create an instance and call the method
myclass = ReverserString()
print(myclass.reverseString('hello'))