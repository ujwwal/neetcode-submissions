class Solution:

    def encode(self, strs: List[str]) -> str:
        rem = ""
        for s in strs:
            # Store each word as: [length] + "#" + [word]
            # Example: ["hi", "code"] -> "2#hi4#code"
            rem += str(len(s)) + "#" + s
        return rem

    def decode(self, s: str) -> List[str]:
        res = []
        i = 0  # Anchor pointer: always starts at the beginning of a word's length

        while i < len(s):
            # 1. Move scout pointer 'j' forward until it finds the '#' delimiter
            j = i
            while s[j] != "#":
                j += 1

            # 2. Slice out the number before '#' and convert it to an integer
            length = int(s[i:j])

            # 3. Find the exact start and end indices of the word
            start = j + 1           # Right after '#'
            end = start + length    # 'length' characters later

            # 4. Extract the word and add it to the result list
            res.append(s[start:end])

            # 5. Jump 'i' to the start of the next encoded word
            i = end

        return res