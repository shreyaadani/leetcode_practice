class Solution:
    def numWaterBottles(self, numBottles: int, numExchange: int) -> int:
        total = 0
        while numBottles >= numExchange:
            total += numExchange
            numBottles -= numExchange

            numBottles += 1

        return total + numBottles    