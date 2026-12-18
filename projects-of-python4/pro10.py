max_requests= 5
requests = [1,1,0,1,1,1,1]
count = 0
for req in requests:
    if req == 0:
        print('invalid request')
        continue
    count = count + 1
    print('valid request' , count)
    if count == max_requests:
        print('rate limit reached')
        break
    
