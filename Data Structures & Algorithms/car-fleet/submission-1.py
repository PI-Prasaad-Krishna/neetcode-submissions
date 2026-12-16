class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        fleets = 0
        car_at = [-1] * target
        stack = []
        for i in range(len(position)):
            car_at[position[i]] = i
        for i in range(len(car_at) - 1, -1, -1):
            if car_at[i] != -1:
                time = (target - i) / speed[car_at[i]]
                if not stack or time > stack[-1]:
                    stack.append(time)
        return len(stack)
            