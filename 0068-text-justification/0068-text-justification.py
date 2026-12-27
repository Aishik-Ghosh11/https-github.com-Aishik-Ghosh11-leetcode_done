class Solution:
    def fullJustify(self, words: list[str], maxWidth: int) -> list[str]:
        res = []
        i = 0
        n = len(words)

        while i < n:
            j = i
            length = 0
            while j < n and length + len(words[j]) + (j - i) <= maxWidth:
                length += len(words[j])
                j += 1
            
            line_words = words[i:j]
            gaps = len(line_words) - 1
            
            if j == n or gaps == 0:
                line = ' '.join(line_words)
                line += ' ' * (maxWidth - len(line))
            else:
                total_spaces = maxWidth - length
                space_each = total_spaces // gaps
                extra = total_spaces % gaps

                line = ''
                for k, word in enumerate(line_words):
                    line += word
                    if k < gaps:
                        line += ' ' * (space_each + (1 if k < extra else 0))
            
            res.append(line)
            i = j
        
        return res