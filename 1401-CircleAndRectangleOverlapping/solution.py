class Solution:
    def checkOverlap(self, radius: int, xCenter: int, yCenter: int, x1: int, y1: int, x2: int, y2: int) -> bool:
        # Circle
        ## (x - xCenter)**2 + (y - yCenter)**2 = r**2
        
        # Square
        ## (x1, y1, x2, y2)
        ## (x1, y1) - bottom left
        ## (x2, y2) - top right
        ## We have to find out if any of square points are inside the circle

        # Solution
        ## =< - because point has to be inside circle
        ## (x - xCenter)**2 + (y - yCenter)**2 =< r**2

        closest_x = max(x1, min(xCenter, x2))
        closest_y = max(y1, min(yCenter, y2))

        distance_x = xCenter - closest_x
        distance_y = yCenter - closest_y
        return distance_x ** 2 + distance_y ** 2 <= radius ** 2
        
