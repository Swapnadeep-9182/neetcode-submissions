class Solution:

    def encode(self, strs: list[str]) -> str:
        str_a = ""
        for word in strs:
            # শব্দের সাইজ (length) বের করে, তার সাথে "#" এবং আসল শব্দটা জুড়ে দিচ্ছি
            str_a += str(len(word)) + "#" + word
        return str_a

    def decode(self, s: str) -> list[str]:
        res = []
        i = 0  # আমাদের মেইন পয়েন্টার, যেটা পুরো স্ট্রিংয়ের ওপর দিয়ে চলবে
        
        while i < len(s):
            # j কে i এর জায়গায় বসালাম। j এবার খুঁজতে বেরোবে পরের '#' টা কোথায় আছে
            j = i
            while s[j] != '#':
                j += 1
            
            # i থেকে j এর মাঝখানের অংশটাই হলো আমাদের শব্দের সাইজ
            length = int(s[i:j])
            
            # '#' এর ঠিক পরের ঘর (j + 1) থেকে শুরু করে length পরিমাণ শব্দ কেটে নিচ্ছি
            word = s[j + 1 : j + 1 + length]
            res.append(word)
            
            # পরের শব্দের সাইজ খোঁজার জন্য i-কে একদম নতুন জায়গায় (নতুন শব্দের শেষে) বসিয়ে দিচ্ছি
            i = j + 1 + length
            
        return res