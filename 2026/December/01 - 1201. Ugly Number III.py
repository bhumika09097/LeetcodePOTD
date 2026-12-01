class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        result = 0
        def countUglyNum(mid):
            ab = lcm(a,b)
            bc = lcm(b,c)
            ac = lcm(a,c)

            abc = lcm(a,b,c)
            count = mid//a + mid//b + mid//c

            count -= mid//ab
            count -= mid//bc
            count -= mid// ac

            count += mid//abc
            return count

        l = 1
        r = 2 * (10**9)

        while l <= r:
            mid = (l + r) // 2

            if countUglyNum(mid) >= n:
                result = mid
                r = mid - 1
            else:
                l = mid + 1

        return result
