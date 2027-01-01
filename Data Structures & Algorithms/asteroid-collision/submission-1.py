class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        s = []

        for e in asteroids:
            alive = True

            while s and s[-1] > 0 and e < 0:
                if -e > s[-1]:
                    s.pop()
                elif -e == s[-1]:
                    s.pop()
                    alive = False
                    break
                else:
                    alive = False
                    break

            if alive:
                s.append(e)

        return s