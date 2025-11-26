Python 3.11.9 (tags/v3.11.9:de54cf5, Apr  2 2024, 10:12:12) [MSC v.1938 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
>>> nums = [10, 25, 8, 56, 89, 56]
... unique_nums = list(set(nums))
... unique_nums.sort()
... print("Second largest:", unique_nums[-2])
