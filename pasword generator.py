import random

digits=['0','1','2','3','4','5','6','7','8','9']
alphabet=['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z','A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
special_punction=["!", "\"", "#", "$", "%", "&", "'", "(", ")", "*", "+", ",", "-", ".", "/", 
 ":", ";", "<", "=", ">", "?", "@", "[", "\\", "]", "^", "_", "`", "{", "|", "}", "~"]

a_digit=input(f'How many digits do you want?')

a_letters=input(f'How many letters do you want?')

a_punction=input('How many punctuation do you want?')

real_pascode=''
for d0 in range (1,int(a_digit)+1):
    d=random.choice(digits)
    real_pascode +=d
for l0 in range(1,int(a_letters)+1):
    l=random.choice(alphabet)
    real_pascode +=l
for p0 in range (1,int(a_punction)+1):
    p=random.choice(special_punction)
    real_pascode+=p

scrambled = ''.join(random.sample(real_pascode, len(real_pascode)))
print(scrambled)
