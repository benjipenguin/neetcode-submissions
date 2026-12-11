class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res = [0] * len(temperatures)
        stack = [] #this is for storing my enumerated values
        for i, t in enumerate(temperatures):
            while len(stack) != 0 and t > stack[-1][1]:
                stackInd, stackTemp = stack.pop()
                res[stackInd] = i - stackInd
            stack.append([i, t])
        return res