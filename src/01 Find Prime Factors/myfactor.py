def get_prime_factors(num):
  primefacts = []
  primenum = 2
  result = 0
  while primenum <= num:  
    if num % primenum == 0:
      primefacts.append(primenum)
      num = num / primenum

    else:
      primenum +=1
  return primefacts

print(get_prime_factors(630))



    

