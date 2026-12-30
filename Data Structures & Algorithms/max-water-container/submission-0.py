class Solution:
    def maxArea(self, heights: List[int]) -> int:
        end = len(heights) - 1
        start = 0
        max_area = 0

        while start != end:

            width = end - start
            height = min(heights[start], heights[end])
            area = height * width
            if area > max_area:
                max_area = area
            if height == heights[start]:
                start += 1
            else:
                end -= 1
        
        return max_area