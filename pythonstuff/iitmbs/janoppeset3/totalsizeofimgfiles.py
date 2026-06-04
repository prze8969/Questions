import tempfile
import sys
filename = "pythonstuff\iitmbs\janoppeset3\input.txt"


img_extensions = {'jpg', 'jpeg', 'png', 'gif'}
# Write your code here, use the variable filename for the filename
with open(filename,'r') as f:
    ans = 0
    for line in f:
        mb , names = line.strip().split(",")
        mb = int(mb)
        if names.split(".")[-1].lower() in img_extensions:
            ans+=mb
print(ans)