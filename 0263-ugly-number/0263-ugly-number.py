class Solution:
    def isUgly(self, n: int) -> bool:
        if n <= 0:
            return False
        if n == 1:
            return True
        factors = []
        while n % 2 == 0:
            factors.append(2)
            n = n // 2
        i = 3
        while i * i <= n:
            while n % i == 0:
                n = n // i
                factors.append(i)
            i += 2
        if n > 2:
            factors.append(n)

        print(factors)
        for num in factors:
            if num == 2 or num == 3 or num == 5:
                continue
            else:
                return False
        return True
                


        
        