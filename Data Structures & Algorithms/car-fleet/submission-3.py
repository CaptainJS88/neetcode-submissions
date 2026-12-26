class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        timeArray = []
        combinedArray = sorted(zip(position, speed), reverse=True)
        fleetCount = 0
        prev_time = 0
        
        for pos, spd in combinedArray:
            time = (target - pos)/spd
            timeArray.append(time)

            if time > prev_time:
                fleetCount += 1
                prev_time = time

        return fleetCount

            
