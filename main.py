import numpy as np

ages = np.array([[1,2,3,4],
                  [5,6,7,8]
                ])

teens = ages [ages < 4]

adults = np.where(ages>=4 , ages, 0)

print(adults)
