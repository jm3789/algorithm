def solution(s):
    answer = 1000
    
    for i in range(len(s), 0, -1):
        now_zipped_s = ""
        pre_word = ""
        cnt = 0
        
        start = 0
        
        while start+i <= len(s):
            new_word = s[start:start+i]

            if pre_word == new_word:
                cnt += 1

            else: 
                if cnt > 1:
                    now_zipped_s += str(cnt) 
                now_zipped_s += pre_word
                cnt = 1
                pre_word = new_word
            
            start += i
                
                
        if cnt > 1:
            now_zipped_s += str(cnt)
        now_zipped_s += pre_word    
        now_zipped_s += s[start:len(s)]

        # print(now_zipped_s)
        answer = min(answer, len(now_zipped_s))
            
    return answer