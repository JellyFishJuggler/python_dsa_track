class Solution:
    def minimumCardPickup(self, cards: list[int]) -> int:
        
        left = 0
        s = set()
        maxi = float('inf')

        for right in range(len(cards)):
            while cards[right] in s:
                maxi = min(maxi, right - left + 1)
                s.remove(cards[left])
                left += 1
            s.add(cards[right])

        return maxi if maxi != float('inf') else -1