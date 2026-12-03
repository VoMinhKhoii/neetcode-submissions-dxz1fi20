class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # product_all = 1
        # zero_count = 0
        # for i in nums:
        #     if i != 0: 
        #         product_all = product_all * i
        #     else:
        #         zero_count += 1

        # if zero_count > 1:
        #     return [0] * len(nums)
        
        # res = []
        # for i in nums:
        #     if zero_count == 1:
        #         if i == 0:
        #             res.append(product_all)
        #         else:
        #             res.append(0)
        #     else:
        #         res.append(int(product_all / i))
        # return res

        #res[i] = nums[0 * i-1] * nums[i+1 * n-1]
        n = len(nums)
        product_left, product_right = 1, 1

        res = [1] * n

        for i in range(n):
            res[i] = product_left
            product_left *= nums[i]
        
        for i in reversed(range(n)):
            res[i] *= product_right
            product_right *= nums[i]
        return res