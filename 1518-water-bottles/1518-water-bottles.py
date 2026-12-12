class Solution:
    def numWaterBottles(self, numBottles: int, numExchange: int) -> int:
        total = 0
        while numBottles >= numExchange:
            k = numBottles // numExchange
            total += numExchange*k
            numBottles -=  numExchange*k

            numBottles += k


        return total + numBottles      