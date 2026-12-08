class Solution:
    def hIndex(self, citations: List[int]) -> int:

        n = len(citations)

        left = 0
        right = n - 1

        # Search for the first position where citations are at least
        # equal to the number of papers remaining.
        while left <= right:

            mid = (left + right) // 2

            # Number of papers from mid to the end of the array.
            papers = n - mid

            # If this paper has enough citations, try finding a bigger H-index.
            if citations[mid] >= papers:
                right = mid - 1

            # Otherwise, move right because we need more citations.
            else:
                left = mid + 1

        # The number of papers from the first valid position is the H-index.
        return n - left


# Time Complexity: O(log n) because binary search cuts the search
# range in half during every iteration.
#
# Space Complexity: O(1) because we only use a few variables.