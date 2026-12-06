from datetime import datetime, timezone

# By seeing the date, we need to set a lower and upper bound for the timestamps, so we use this. After that, we try all possible timestamps.
LO = int(datetime(2026,12,4,0,0,0,tzinfo=timezone.utc).timestamp())
HI = int(datetime(2026,12,4,23,59,59,tzinfo=timezone.utc).timestamp())

import random
from Crypto.Cipher import AES
from Crypto.Util.Padding import unpad

ct = '109bdbf519f8935936615ee367fa33a0eab2d7f7de04e36598128545ec000d2e5bab563bde38c35dbd5686aa09f60242'
ct = bytes.fromhex(ct)

for t in range(LO-1, HI+1):
    random.seed(t)
    key = random.randbytes(16)
    iv = random.randbytes(16)
    # A seed always repeats the same values. So this assures that these are the same key and IV. 

    # print(t, key.hex(), iv.hex()) # If you want some "logging", I guess.
    cipher = AES.new(key,AES.MODE_CBC,iv)
    try: # We try to decrypt it. As we Romanians say, "cu 'Mniezo înainte!".
        dec = cipher.decrypt(ct)
        print("\n",unpad(dec,AES.block_size).decode())
        break # We found the flag. There is no use in continuing. So we stop.
    except:
        continue # I can't write nothing, can I?