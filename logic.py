nums=[0]


largest=nums[0]
for i in range(len(nums)):
    if nums[i]>largest:
        largest=nums[i]
print(largest)


nums=[2,3,35,55,1]
largest=nums[0]
second=nums[1]
for i in range(len(nums)):
    if nums[i]>largest:
        second=largest
        largest=nums[i]
    elif nums[i]<largest and nums[i]>second:
        second=nums[i]
print(second)
nums=[2,3,55,55,1] 
sum=0
for i in nums:
    sum=sum+i
print(sum)
num=15
i=2
if num<=1:
    print("not prime")
else:
    while i*i<= num:
        
        if num%i==0:
            print("not prime")
            break
        i=i+1
    else:
        print("prime")

num=900
sum=0
while num >0:
    r=num%10
    sum= sum+r
    num=num//10
print(sum)
num=1234567
sum=1
while num >0:
    r=num%10
    sum= sum*r
    num=num//10
print(sum)
num=1234567
sum=0
for i in str(num):
    if int(i)%2==0:
        sum=sum+int(i)
print(sum)
num=1234567
sum=0
while num >0:
    r=num%10
    if r%2==0:
        sum= sum+r
    num=num//10
    print(sum)




        


