def expandString(S):
    dict={}
    output=""
    for i in range(len(S)):
        if S[i] not in dict:
            dict[S[i]] = i+1
            output+=dict[S[i]]*S[i]
            if i != len(S) - 1:
                output += "-"
        else:
            output+=dict[S[i]]*S[i]
            if i != len(S) - 1:
                output += "-"
    return output            
S = "abcaba"       
print(expandString(S))