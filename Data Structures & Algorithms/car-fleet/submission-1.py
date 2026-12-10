class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        fleets = []

        cars = [(car_position, car_speed) for car_position, car_speed in zip(position, speed)]
        cars = sorted(cars, reverse=True)

        for car_position, car_speed in cars:
            time_to_reach_target = (target - car_position) / car_speed
            if not fleets or fleets[-1] < time_to_reach_target:
                fleets.append(time_to_reach_target)

        return len(fleets)