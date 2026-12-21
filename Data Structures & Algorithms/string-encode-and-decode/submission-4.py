class Solution:
    # turn string into some number, like pass each letter into a certain key, 
    # basically what sha265 does but we implement it manually right?  - wrong, hashing is not encoding
# obviously I can use non-ascii as delimiter, but that's too easy, but you still say it out to the interviewer. 
# also need to what are included in ascii: space, separator, letters, numbers (0-9), symbols, punctuations

    def encode(self, strs: List[str]) -> str:
        new_strs = []
        for s in strs:
            new_s = str(len(s))+'#'+s
            new_strs.append(new_s)
        
        return ''.join(new_strs)

    def decode(self, s: str) -> List[str]:
        print('s: ', s)
        strs = []
        #length_ind, s_end = 0, 1, introduce error, because s_end is set arbitray, and was later used to determine when the loop end, so for case like encoded string '0#', the loop will never start
        length_start, length_end = 0, 0
        # while s_end < len(s)-1:
        while length_start < len(s):
            while s[length_end] != '#':
                length_end += 1
            s_len = int(s[length_start : length_end])
            print('l start: ', length_start)
            print('l end: ', length_end)
            strs.append(s[length_end+1 : length_end + s_len + 1])
            length_start = length_end = length_end + s_len + 1
            print('length_')
        return strs
        