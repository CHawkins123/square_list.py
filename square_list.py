# Author: Caitlyn Hawkins
# GitHub username: CHawkins123
# Date: 8/6/25
# Description: Function takes a list of numbers
#              and replaces each value with its
#              square


def square_list(nums):
    """
    Squares each number in the list and changes the original list
    :param nums: A list of numbers that are squared
    :return: none
    """
    for i in range(len(nums)):
        nums[i] = nums[i] * nums[i]

