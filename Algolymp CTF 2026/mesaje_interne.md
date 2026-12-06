# Mesaje interne

AES-CTR is just OTP with extra steps. You heard me.

As the key and nonce stay constant, this is just a Many Time Pad, so we can just use https://github.com/CameronLonsdale/MTP to complete the text and to find the flag.

Note: Five minutes after I finished this challenge, a staff member came into the room and had me explain to him how I solved this challenge and another cryptography one in the span of 7 minutes. That was fun.