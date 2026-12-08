class Solution:
    def optimizeAirRoutes(self, maxTravelDist, forwardRouteList, returnRouteList):

        # Sort both lists by distance so we can use two pointers.
        forwardRouteList.sort(key=lambda x: x[1])
        returnRouteList.sort(key=lambda x: x[1])

        left = 0
        right = len(returnRouteList) - 1

        max_distance = -1
        result = []

        # Try combining the smallest forward distance with the largest return distance.
        while left < len(forwardRouteList) and right >= 0:

            forward_id, forward_dist = forwardRouteList[left]
            return_id, return_dist = returnRouteList[right]

            total = forward_dist + return_dist

            # If the total is within the limit, check whether it is the best combination.
            if total <= maxTravelDist:

                # A better distance means we should replace our previous results.
                if total > max_distance:
                    max_distance = total
                    result = [[forward_id, return_id]]

                # If the distance is equal, keep this pair as well.
                elif total == max_distance:
                    result.append([forward_id, return_id])

                # Try a larger forward distance to get closer to the limit.
                left += 1

            else:
                # The total is too large, so try a smaller return distance.
                right -= 1

        return result if result else [[]]


# Time Complexity: O(n log n + m log m)
# Sorting takes O(n log n + m log m), and the two-pointer scan takes O(n + m).

# Space Complexity: O(1) auxiliary space, excluding sorting and the output list.