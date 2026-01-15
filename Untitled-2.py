'''s= "racecar"
t= "carrace"
s_len = len(s)
t_len = len(t)
s_dict = {}
t_dict = {}
for i in range(s_len):
    if s[i] in s_dict:
        s_dict[s[i]] += 1
    else:
        s_dict[s[i]] = 1  

for i in range(t_len):
    if t[i] in t_dict:
        t_dict([t[i]]) += 1
    else:
        t_dict[t[i]] = 1 

if s_dict == t_dict:
    print("Anagram")
 '''
s = "racecar"
t = "carrace"

s_len = len(s)
t_len = len(t)

s_dict = {}
t_dict = {}
if s_len != t_len:
    print("Not anagram")
    exit()
for i in range(s_len):
    if s[i] in s_dict:
        s_dict[s[i]] += 1
    else:
        s_dict[s[i]] = 1  

for i in range(t_len):
    if t[i] in t_dict:
        t_dict[t[i]] += 1
    else:
        t_dict[t[i]] = 1 

if s_dict == t_dict:
    print("Anagram")
else:
    print("Not anagram")
 
